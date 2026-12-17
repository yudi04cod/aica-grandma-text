"""Grandma's funniest one-line text message."""
import os

LINE = (
    "Dear, I liked your photo 47 times — the button kept dodging. "
    "Also, how do I un-send soup to your cousin?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
