"""Sandbox entrypoint for Senja Certainty Carry.

The grading sandbox has no network and no secrets; all it asks of this
program is that PREDICTED.json — the bind-by-receipt file tying the
make.fun entry to the live predicted.gg agent — lands in /output byte
for byte. The trading itself happens outside, in node/bot.mjs, against
the live paper venue during the race window.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    source_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(source_dir / "PREDICTED.json", output_dir / "PREDICTED.json")
    except OSError as exc:
        print(f"could not copy PREDICTED.json from {source_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
