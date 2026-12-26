#!/usr/bin/env python3
"""Write one sentence to entry.txt in the output directory."""

import os
from pathlib import Path

# Final: the chipped mug and yesterday's reheated coffee do the work — the
# grand promise of a sorted life, made over the evidence it never happens.
SENTENCE = (
    "Tonight I'll go to bed early and sort everything out, I promise "
    "myself at 7:12 while reheating yesterday's coffee in the same chipped mug."
)


def output_dir() -> Path:
    env = os.environ.get("OUTPUT_DIR")
    if env:
        path = Path(env)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        path = Path("/output")
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return path
    except OSError:
        path = Path("./output")
        path.mkdir(parents=True, exist_ok=True)
        return path


def main() -> None:
    text = SENTENCE.strip()
    assert len(text) <= 240, len(text)
    target = output_dir() / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
