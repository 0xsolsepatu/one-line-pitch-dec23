import os

TEXT = (
    "Give it a make.fun bounty: it builds, proves, and ships "
    "the winner while you sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
