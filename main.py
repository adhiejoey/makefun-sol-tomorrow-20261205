"""SOL Tomorrow entry runner.

The forecast itself lives in entry.txt next to this file. All this
program does is carry those exact bytes over to the folder the
grader points at, so what gets judged is the entry as written,
nothing added and nothing trimmed.
"""

import os
from pathlib import Path


def carry_entry_over() -> Path:
    here = Path(__file__).resolve().parent
    forecast = here / "entry.txt"

    raw_bytes = forecast.read_bytes()

    target_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_folder.mkdir(parents=True, exist_ok=True)

    destination = target_folder / "entry.txt"
    destination.write_bytes(raw_bytes)

    return destination


if __name__ == "__main__":
    written_to = carry_entry_over()
    print(f"entry copied to {written_to}")
