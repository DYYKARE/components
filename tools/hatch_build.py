"""Put the bundle in the wheel, as spidder_ui/__init__.py.

hatchling runs this when it builds the wheel (see pyproject.toml). It writes
the bundle tools/bundle.py makes to build/package/, with the `py.typed`
marker that tells type checkers the components have types, and adds both
to the wheel.
"""

from __future__ import annotations

import sys
from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class BundleHook(BuildHookInterface):
    PLUGIN_NAME = "custom"

    def initialize(self, version: str, build_data: dict) -> None:
        root = Path(self.root)
        sys.path.insert(0, str(root / "tools"))
        import bundle

        try:
            text = bundle.bundle(otherwise=f"spidder-ui {self.metadata.version}")
        except bundle.BundleError as err:
            raise SystemExit(f"error: {err}") from None
        package = root / "build" / "package"
        package.mkdir(parents=True, exist_ok=True)
        (package / "__init__.py").write_text(text)
        (package / "py.typed").write_text("")
        build_data["force_include"][str(package / "__init__.py")] = "spidder_ui/__init__.py"
        build_data["force_include"][str(package / "py.typed")] = "spidder_ui/py.typed"
