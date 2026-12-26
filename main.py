#!/usr/bin/env python3
"""Empty coffee mug text message entry."""
import os

TEXT = (
    "3:01 PM. You just whispered 'I need coffee' to the mug "
    "empty since noon. I'm the house. Go get the tenant."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
