"""Multipage wrapper around thermal/app.py.

The page and the standalone app are the same UI, so this loads the standalone
module and calls it rather than keeping a second copy in step by hand. It is
loaded by path rather than imported, because `thermal/src` already owns the
name `thermal`, so making this directory a package would collide with it.
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "thermal" / "src"))

_spec = importlib.util.spec_from_file_location(
    "thermal_app", REPO_ROOT / "thermal" / "app.py"
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

_module.main()
