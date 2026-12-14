import os
from pathlib import Path


# Keep the setup and punchline separate for readability; preserve the joining space.
SETUP = (
    "Sorry, running 10 minutes behind — my bus driver missed the stop, "
    "apologised to the whole bus, "
)
PUNCHLINE = "then missed the next one explaining why."
TEXT = SETUP + PUNCHLINE


def main() -> None:
    if not TEXT.strip():
        raise ValueError("The excuse must not be empty or whitespace-only.")
    if "\r" in TEXT or "\n" in TEXT:
        raise ValueError("The excuse must be a single line.")
    if len(TEXT) > 140:
        raise ValueError("The excuse must not exceed 140 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
