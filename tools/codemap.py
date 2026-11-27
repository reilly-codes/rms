#!/usr/bin/env python3
"""codemap: zero-LLM code map for a Python project. Stdlib only.
Usage:
  python tools/codemap.py build [root]   build or update (only changed files are re-read)
  python tools/codemap.py check [root]   exit 1 if the map is stale
  python tools/codemap.py find TEXT      search names
  python tools/codemap.py show NAME      where defined, who calls it, what it calls
  python tools/codemap.py deps FILE      imports and imported-by
Output: .agent/codemap/ (CODEMAP.md index, one small .md per folder, routes.md, graph.json)
"""
import ast
import hashlib
import json
import os
import sys
from collections import defaultdict

OUT = ".agent/codemap"
SKIP = {".git", "venv", ".venv", "__pycache__", "node_modules", ".agent", "graphify-out", "alembic", "build", "dist"}
HTTP = {"get", "post", "put", "patch", "delete"}


def files(root):
    for d, dirs, fs in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP and not x.startswith("."))
        for f in sorted(fs):
            if f.endswith(".py"):
                yield os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")


def modname(path):
    m = path[:-3].replace("/", ".")
    return m[:-9] if m.endswith(".__init__") else m


def read(root, path):
    return open(os.path.join(root, path), encoding="utf-8", errors="ignore").read()


def sha(text):
    return hashlib.sha1(text.encode()).hexdigest()


def parse(root, path):
    src = read(root, path)
    d = {"hash": sha(src), "path": path, "imports": [], "from": {}, "classes": [], "funcs": [],
         "routes": [], "lines": src.count("\n") + 1}
    try:
        tree = ast.parse(src)
    except SyntaxError:
        d["error"] = "syntax error"
        return d
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            d["imports"] += [a.name for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module and n.level == 0:
            d["imports"].append(n.module)
            for a in n.names:
                d["from"][a.asname or a.name] = [n.module, a.name]

    prefix = ""
    for n in tree.body:
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and getattr(n.value.func, "id", "") == "APIRouter":
            for k in n.value.keywords:
                if k.arg == "prefix" and isinstance(k.value, ast.Constant):
                    prefix = k.value.value

    def calls(fn):
        out = set()
        for c in ast.walk(fn):
            if isinstance(c, ast.Call):
                f = c.func
                if isinstance(f, ast.Name):
                    out.add(f.id)
                elif isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
                    out.add(f.value.id + "." + f.attr)
        return sorted(out)

    def func_info(n):
        for dec in n.decorator_list:
            if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Attribute) and dec.func.attr in HTTP:
                p = dec.args[0].value if dec.args and isinstance(dec.args[0], ast.Constant) else "?"
                d["routes"].append({"method": dec.func.attr.upper(), "path": prefix + (p if p != "/" or not prefix else ""), "func": n.name, "line": n.lineno})
        return {"name": n.name, "line": n.lineno, "calls": calls(n)}

    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            d["funcs"].append(func_info(n))
        elif isinstance(n, ast.ClassDef):
            bases = [ast.unparse(b) for b in n.bases]
            table = any(k.arg == "table" and getattr(k.value, "value", None) is True for k in n.keywords)
            meths = [func_info(m) for m in n.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]
            d["classes"].append({"name": n.name, "line": n.lineno, "bases": bases, "table": table,
                                 "methods": [m["name"] for m in meths]})
            for m in meths:
                m["name"] = n.name + "." + m["name"]
                d["funcs"].append(m)
    return d


def build(root):
    cache_file = os.path.join(root, OUT, "cache.json")
    cache = json.load(open(cache_file)) if os.path.exists(cache_file) else {}
    new, changed = {}, 0
    for p in files(root):
        if p in cache and cache[p]["hash"] == sha(read(root, p)):
            new[p] = cache[p]
        else:
            new[p] = parse(root, p)
            changed += 1
    removed = len(set(cache) - set(new))
    os.makedirs(os.path.join(root, OUT), exist_ok=True)
    json.dump(new, open(cache_file, "w"))
    graph(root, new)
    return len(new), changed, removed


def graph(root, data):
    mods = {modname(p): p for p in data}
    nodes, edges, func_ids = [], [], {}
    for p, d in data.items():
        m = modname(p)
        nodes.append({"id": p, "kind": "file", "lines": d["lines"]})
        for c in d["classes"]:
            nodes.append({"id": f"{p}:{c['name']}", "kind": "table" if c["table"] else "class", "line": c["line"]})
            edges.append([p, f"{p}:{c['name']}", "defines"])
        for f in d["funcs"]:
            fid = f"{p}:{f['name']}"
            func_ids[(m, f["name"])] = fid
            nodes.append({"id": fid, "kind": "func", "line": f["line"]})
            edges.append([p, fid, "defines"])
        for i in sorted(set(d["imports"])):
            if i in mods and mods[i] != p:
                edges.append([p, mods[i], "imports"])
    for p, d in data.items():
        m = modname(p)
        for f in d["funcs"]:
            src = f"{p}:{f['name']}"
            for c in f["calls"]:
                target = None
                if c in d["from"]:
                    target = func_ids.get(tuple(d["from"][c]))
                elif "." in c:
                    a, attr = c.split(".", 1)
                    if a in d["from"]:
                        mm, nm = d["from"][a]
                        target = func_ids.get((mm + "." + nm, attr)) or func_ids.get((mm, nm + "." + attr))
                else:
                    target = func_ids.get((m, c))
                if target and target != src:
                    edges.append([src, target, "calls"])
    json.dump({"nodes": nodes, "edges": edges}, open(os.path.join(root, OUT, "graph.json"), "w"))
    write_md(root, data, edges)


def write_md(root, data, edges):
    imports = defaultdict(set)
    used_by = defaultdict(set)
    for a, b, k in edges:
        if k == "imports":
            imports[a].add(b)
            used_by[b].add(a)
    groups = defaultdict(list)
    for p in data:
        parts = p.split("/")
        key = "/".join(parts[:2]) if len(parts) > 2 else (parts[0] if len(parts) == 2 else ".")
        groups[key].append(p)
    routes = [(r["method"], r["path"], p, r["func"], r["line"]) for p, d in data.items() for r in d["routes"]]
    out = os.path.join(root, OUT)
    for f in os.listdir(out):
        if f.endswith(".md"):
            os.remove(os.path.join(out, f))
    nc = sum(len(d["classes"]) for d in data.values())
    nf = sum(len(d["funcs"]) for d in data.values())
    index = ["# CODEMAP (generated, do not edit)",
             f"files={len(data)} classes={nc} funcs={nf} routes={len(routes)}",
             "Read ONE part below, not all. Then open only the file you need.", "", "## Parts"]
    for g, ps in sorted(groups.items()):
        name = g.replace("/", "_").replace(".", "root") + ".md"
        index.append(f"- {name}: {g} ({len(ps)} files)")
        lines = [f"# {g}"]
        for p in sorted(ps):
            d = data[p]
            lines.append(f"## {p} ({d['lines']} lines)")
            if d.get("error"):
                lines.append("  SYNTAX ERROR")
            if imports[p]:
                lines.append("  imports: " + ", ".join(sorted(imports[p])))
            if used_by[p]:
                lines.append("  used by: " + ", ".join(sorted(used_by[p])))
            for c in d["classes"]:
                tag = " [TABLE]" if c["table"] else ""
                b = f"({', '.join(c['bases'])})" if c["bases"] else ""
                lines.append(f"  class {c['name']}{b}{tag} L{c['line']}")
            for f in d["funcs"]:
                if "." not in f["name"]:
                    lines.append(f"  def {f['name']} L{f['line']}")
            for r in d["routes"]:
                lines.append(f"  route {r['method']} {r['path']} -> {r['func']} L{r['line']}")
        open(os.path.join(out, name), "w").write("\n".join(lines) + "\n")
    rl = ["# routes"] + [f"{m} {pa} -> {p}:{fn} L{ln}" for m, pa, p, fn, ln in sorted(routes, key=lambda x: (x[1], x[0]))]
    open(os.path.join(out, "routes.md"), "w").write("\n".join(rl) + "\n")
    index += ["- routes.md: every API route, one line each", "",
              "Commands: find TEXT | show NAME | deps FILE | build (update)"]
    open(os.path.join(out, "CODEMAP.md"), "w").write("\n".join(index) + "\n")


def load(root):
    g = os.path.join(root, OUT, "graph.json")
    if not os.path.exists(g):
        sys.exit("No map yet. Run: python tools/codemap.py build")
    return json.load(open(g))


def stale(root):
    c = os.path.join(root, OUT, "cache.json")
    if not os.path.exists(c):
        return ["(no map)"]
    cache = json.load(open(c))
    bad = [p for p in files(root) if p not in cache or cache[p]["hash"] != sha(read(root, p))]
    bad += [p for p in cache if not os.path.exists(os.path.join(root, p))]
    return bad


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    cmd, arg = a[0], (a[1] if len(a) > 1 else None)
    root = arg if cmd in ("build", "check") and arg else "."
    if cmd == "build":
        n, ch, rm = build(root)
        print(f"MAP OK: {n} files, {ch} changed, {rm} removed -> {OUT}/CODEMAP.md")
    elif cmd == "check":
        b = stale(root)
        print("MAP FRESH" if not b else "MAP STALE: " + ", ".join(b[:10]))
        sys.exit(1 if b else 0)
    elif cmd == "find" and arg:
        g = load(root)
        hits = [n for n in g["nodes"] if arg.lower() in n["id"].lower()][:15]
        for n in hits:
            print(f"{n['kind']:5} {n['id']}" + (f" L{n['line']}" if "line" in n else ""))
        if not hits:
            print("no match")
    elif cmd == "show" and arg:
        g = load(root)
        ids = [n["id"] for n in g["nodes"] if n["id"].split(":")[-1] == arg or n["id"] == arg][:5]
        if not ids:
            print("no match; try: find " + arg)
        for i in ids:
            print(i)
            print("  calls:     " + (", ".join(sorted({b for x, b, k in g["edges"] if x == i and k == "calls"})) or "-"))
            print("  called by: " + (", ".join(sorted({x for x, b, k in g["edges"] if b == i and k == "calls"})) or "-"))
    elif cmd == "deps" and arg:
        g = load(root)
        print("imports:  " + (", ".join(sorted({b for x, b, k in g["edges"] if x == arg and k == "imports"})) or "-"))
        print("used by:  " + (", ".join(sorted({x for x, b, k in g["edges"] if b == arg and k == "imports"})) or "-"))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
