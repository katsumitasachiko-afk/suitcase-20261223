import os
from pathlib import Path

ENTRY = (
    "You dragged me up 36 concrete steps on my back wheels to get home, "
    "then carried me the last 6 feet so I wouldn’t scratch the hardwood."
)

if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
