"""Write the funniest excuse to /output/entry.txt.

Run locally with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "I finished at 11:59. Your clock said 12:00. I have filed a bug report against your clock."

if not 1 <= len(ENTRY) <= 240:
    raise ValueError("Entry must contain between 1 and 240 characters")
if not any(not character.isspace() for character in ENTRY):
    raise ValueError("Entry must contain at least one non-whitespace character")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "entry.txt"
expected_bytes = ENTRY.encode("utf-8")
output_path.write_bytes(expected_bytes)
if output_path.read_bytes() != expected_bytes:
    raise RuntimeError(f"Written entry bytes did not match expected UTF-8 bytes at {output_path}")

print(f"Wrote {len(ENTRY)} characters to {output_path}")
print(ENTRY)
