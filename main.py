"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt (gate: 1-200 characters).
"""

import os

LINE = (
    "Yesterday's nasi goreng: fry cold rice in shallot oil until the grains "
    "crackle, splash kecap manis in last so it caramelises, not burns, then "
    "eat it steaming from the wok; plates are for guests."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
