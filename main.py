from pathlib import Path
import os
import sys

source = Path(__file__).with_name("entry.txt")
try:
    entry = source.read_text(encoding="utf-8")
except FileNotFoundError:
    print("", file=sys.stderr)
    raise SystemExit(1)

lines = entry.splitlines()
if len(lines) != 1 or not lines[0] or lines[0] != lines[0].strip(" "):
    raise SystemExit(1)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(entry, encoding="utf-8")
print(len(lines[0]))
