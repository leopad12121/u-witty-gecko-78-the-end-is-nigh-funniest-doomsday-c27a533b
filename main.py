"""Write the one-line doomsday prediction to /output/entry.txt.

The prediction is the model itself speaking: it ran 9,417,203 simulations
and every one ends the same way — Tuesday, rain, and Brad saying
"I told you so." Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

PREDICTION = (
    "My model ran 9,417,203 simulations and every one ends the same way: "
    "Tuesday, rain, and Brad saying 'I told you so.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
