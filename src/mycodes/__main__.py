"""Allow running ``python -m mycodes``."""

from __future__ import annotations

from mycodes.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
