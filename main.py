"""One-line entry: the battery films the encore, then dies finding the Uber."""

import os

# The whole entry is this single line; everything below only delivers it.
LINE = "You film the encore at 96% brightness for eleven minutes, then ask me to find the Uber; I die as your confetti cannon."


def write_primary(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o644)
    except OSError:
        pass


def write_local_best_effort(text):
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


def main():
    text = LINE + "\n"
    write_primary(text)
    write_local_best_effort(text)
    print(LINE)


if __name__ == "__main__":
    main()
