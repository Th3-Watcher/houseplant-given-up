"""Entry: one line from a houseplant that has given up (comedy, text-judge)."""
import os
from pathlib import Path

# The plant's last communication attempt, and the owner's answer.
LINE = """I dropped a leaf on the carpet as a message. You vacuumed it. Message received."""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
