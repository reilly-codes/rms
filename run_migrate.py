#!/usr/bin/env python
import sys
from alembic.config import Config
from alembic.command import upgrade as cmd_upgrade, revision as cmd_revision  # Alembic>=2.0
import alembic.command

cfg = Config("alembic.ini")
cfg.set_main_option("script_location", "alembic/versions")
cmd = sys.argv[1] if len(sys.argv)>1 else "upgrade head"
getattr(command, cmd)(cfg, "head")
print(f"Run migration: {cmd} head -> ok")
