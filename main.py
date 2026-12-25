"""The Resolution I Already Broke: one funny line."""
import os

LINE = (
    "My resolution was no snacks after dinner. It's January 1st, "
    "12:04 a.m., and I'm reading this off a chip bag."
)


assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
