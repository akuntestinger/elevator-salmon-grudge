"""Elevator salmon grudge: writes the one-line excuse to entry.txt."""

import os

ENTRY = "I stopped between 6 and 7 because Dale on 7 is microwaving salmon again, and I refuse to open my doors and let that warm fish fog move in."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
