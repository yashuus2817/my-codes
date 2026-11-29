"""Allow running ``python -m my_codes``."""

from __future__ import annotations

from my_codes.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
