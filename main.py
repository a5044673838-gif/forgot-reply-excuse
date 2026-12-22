"""Write a one-line excuse for forgetting to reply to a text.

The program is deterministic: every run writes the same single
English sentence, encoded as UTF-8, to /output/entry.txt, creating
the /output directory first if it does not already exist.
"""

import os

ENTRY = (
    "My notifications staged an intervention over your text, agreed it "
    "deserved a thoughtful reply, formed a committee, and adjourned "
    "without ever telling me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
