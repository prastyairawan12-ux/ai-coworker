import os

LINE = "My AI coworker finished my work, then booked a meeting to ask why I look so replaceable."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
