"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = 'App deleted all 4,000 photos right after I tapped "Yes, delete all 4,000 photos"'


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
