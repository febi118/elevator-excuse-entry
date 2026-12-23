import os

ENTRY = (
    "I stopped between 4 and 5 because 5's toddler licked every button "
    "under my alarm while his mother filmed it, and I'm not opening "
    "until she disinfects my face."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
