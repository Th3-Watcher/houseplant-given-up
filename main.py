"""Entry: one line from a houseplant that has given up (comedy, text-judge)."""
import os
from pathlib import Path

# Months of protest, met with an appliance upgrade.
LINE = """I've been dropping leaves on the carpet all month. You bought a stronger vacuum."""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
