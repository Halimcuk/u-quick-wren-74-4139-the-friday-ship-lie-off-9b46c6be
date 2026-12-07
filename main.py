"""Friday Ship Lie-Off entry: write the one-line lie to /output/entry.txt.

Deterministic: the same line is written on every run.
"""

import os

ENTRY = "It's just a config-only change, tests passed on my machine, and if anything breaks I'll hotfix it Monday before anyone notices."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
