export const CodeMapPlugin = async ({ $, directory }) => {
  return {
    event: async ({ event }) => {
      if (event.type === "session.idle" || event.type === "file.edited") {
        await $`python tools/codemap.py build`.cwd(directory).quiet().nothrow()
      }
    },
  }
}