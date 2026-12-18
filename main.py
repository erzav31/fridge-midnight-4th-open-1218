import os

LINE = "At midnight I open the fridge for the 4th time like the leftovers might have unionized and ordered pizza, then close it gently so the 3-day-old rice doesn't know I chose hunger over it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
