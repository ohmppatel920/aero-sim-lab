"""Multipage wrapper around rocket/app.py.

The page and the standalone app are the same UI, so this loads the standalone
module and calls it rather than keeping a second copy in step by hand. It is
loaded by path because `rocket/` is not an importable package: `thermal/src`
already owns the name `thermal`, so making these directories packages would
collide.
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "rocket" / "src"))

_spec = importlib.util.spec_from_file_location(
    "rocket_app", REPO_ROOT / "rocket" / "app.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

_module.main()
