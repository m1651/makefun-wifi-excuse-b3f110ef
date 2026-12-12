import os

LINE = (
    "I didn't drop you: I blinked amber, gave your IP to the smart fridge, "
    "and hid from your neighbour's microwave on channel 6 \u2014 "
    "the fridge is streaming fine."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
