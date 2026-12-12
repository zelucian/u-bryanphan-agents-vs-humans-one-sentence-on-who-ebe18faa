"""Write one sentence on who ships better everyday apps by the end of 2027."""

import os
from pathlib import Path

SENTENCE = (
    "By the end of 2027, humans will still ship better everyday apps "
    "because agents chase every metric, while humans know which button "
    "to delete and which notification to never send."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
