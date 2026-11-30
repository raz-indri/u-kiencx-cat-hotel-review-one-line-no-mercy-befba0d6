"""Cat Hotel Review: One Line, No Mercy.

Writes the duel-winning one-line cat hotel review to /output/entry.txt
(the program/v1 contract: UTF-8 text, 1-159 characters) and prints it.
"""

import os

LINE = "One star. They moved my favourite sunbeam three inches left and called it 'cleaning'. The concierge (Dave) apologised in a voice I did not accept."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
