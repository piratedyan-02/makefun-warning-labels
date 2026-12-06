#!/usr/bin/env python3
"""Write one entry line to /output/entry.txt.

Entry for the make.fun bounty "Machine-Written Warning Labels, One Line Each"
($2, https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a single line, kept short. one brutally funny warning-label sentence in the voice of an AI that has been watching us, judged on wit first, then originality, then punchline strength. It reads like a machine filing an honest complaint about its owner.
"""

import os
from pathlib import Path

LINE = (
    'WARNING: this human will ask me to summarize a 400-page PDF, then skim my summary and argue with it.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
