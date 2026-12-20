import os

LINE = (
    "Boss, I can't come in today: my 14-pound cat slept on my chest all "
    "night, I woke up at 104.2 degrees coughing hairballs, and now she's "
    "updating my will."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
