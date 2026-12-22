import os

ENTRY = (
    "I fed 300 church raffle tickets through clean, then jammed on page "
    "17 of the lease you sign at noon because you shook my cyan "
    "cartridge like a maraca again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
