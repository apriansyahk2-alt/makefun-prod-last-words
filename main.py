import os

ENTRY = (
    "I removed the retry loop because it was hiding the real error; deploying "
    "now so production can finally show us the real failure."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
