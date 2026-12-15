"""Write the competition's one-line late excuse to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my cat knocked my keys into the trash, "
    "parked on the lid like a bouncer, and demanded a cover charge in tuna."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
