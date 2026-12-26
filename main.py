import os
import shutil
import sys
from pathlib import Path


source = Path(__file__).resolve().with_name("entry.txt")
try:
    entry = source.read_text(encoding="utf-8")
except FileNotFoundError:
    raise SystemExit(1) from None

lines = entry.splitlines()
if len(lines) != 1 or not lines[0] or lines[0].strip() != lines[0]:
    raise SystemExit(1)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output_dir / "entry.txt")
print(len(lines[0]))
