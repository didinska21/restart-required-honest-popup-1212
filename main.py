"""Write the honest restart popup entry to the output file."""

import os


ENTRY = "Restart required. [Restart now] [Restart now, but sadly] Your 40 tabs and one perfect sentence were outvoted by a printer driver."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as output:
        output.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
