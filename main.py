"""Deterministic make.fun entry writer for pillow0711 (@berkahmuse-2)."""
import os

ENTRY = "You're late because your dream froze at 'and the killer is—'. I hid the ending in my stuffing and kept you under for the reveal."
MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit(f"entry must be one line of 1-{MAX_CHARS} characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
