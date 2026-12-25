import os

ENTRY = (
    "In 2030, the florist will send condolences before my family calls, "
    "and I'll thank strangers for grieving a loss I haven't been told about."
)


def main():
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "gate: 1-180 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
