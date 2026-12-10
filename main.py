"""Write one original one-sentence developer horror story to entry.txt."""

import os


STORY = (
    "I deployed on Friday night, ran rm -rf in the wrong folder, "
    "and discovered the database had no backup while production burned."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY + "\n")


if __name__ == "__main__":
    main()
