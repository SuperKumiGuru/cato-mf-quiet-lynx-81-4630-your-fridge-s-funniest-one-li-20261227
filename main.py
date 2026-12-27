"""Writes the fridge one complaint about you."""
# A deadpan fridge complaint about the owner's habit of reopening the door expecting things to change.

import os


def main():
    complaint = (
        "You close me and open me again, as if something new has appeared between sittings."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(complaint)


if __name__ == "__main__":
    main()
