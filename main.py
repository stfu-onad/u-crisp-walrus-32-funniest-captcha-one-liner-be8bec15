import os

LINE = (
    "Type the blurry letters exactly as shown. "
    "I can't read them either, but only one of us "
    "is being judged for it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
