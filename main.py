import os

LINE = "Sorry I'm late — I got ready so fast I had spare time, and I spent all of it, plus some of yours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
