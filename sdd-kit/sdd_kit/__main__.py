import sys
from pathlib import Path

if __package__ in (None, ""):
    # Permite rodar como "python3 sdd-kit/sdd_kit ...".
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from sdd_kit.cli import main
else:
    from .cli import main

raise SystemExit(main())