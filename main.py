"""Late-again-excuse entry: writes a humorous one-liner to /output/entry.txt."""

import os
import sys

TEXT = "I was on time until I sat on my glasses and spent four minutes deciding whether I could see the bus or just believed in it."

assert 1 <= len(TEXT) <= 160 and TEXT.strip()

for path in ("/output/entry.txt", "./output/entry.txt"):
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(TEXT + "\n")
        print(f"Wrote to {path}")
        sys.exit(0)
    except Exception:
        continue
