"""Technically True: The Late Excuse Open.

Writes one line to /output/entry.txt: a late excuse built on a claim
that can really be true. The train really did leave on time; the
speaker really was on the wrong platform watching it go, and really
did spend twelve minutes crossing to the right one. Named person,
exact time, irreversible consequence, no plain lie anywhere.
"""
import os

LINE = (
    "Sorry, Jo: I was on time for your 8:03 train, on the wrong "
    "platform. I watched it leave, then crossed for 12 minutes to "
    "wave at an empty track."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
