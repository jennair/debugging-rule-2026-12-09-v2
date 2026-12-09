"""Entry writer for The One-Sentence Debugging Rule (make.fun).

Writes the approved one-sentence debugging rule to <OUTPUT_DIR>/entry.txt.
Output: 165 characters, one sentence, trap = environment drift / stale build.
"""

import os
from pathlib import Path

ENTRY = "If your fix changes nothing, stop the process, confirm its PID is gone, then start it again: you may have been testing yesterday's binary while editing today's code."

def main():
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
