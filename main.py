import os

ENTRY = "Sorry, boss — my cat's asleep on my warm shoes giving me the unblinking stare, and I'd rather miss the 9 a.m. than break our treaty."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) < 160, f"entry too long: {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
