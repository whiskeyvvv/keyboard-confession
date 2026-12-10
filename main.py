import os

# The keyboard confesses in its own voice. Of everything typed on it,
# one sentence has survived three years of Fridays unedited, undeleted,
# and entirely unmeant -- and the backspace key, which reads every
# draft, has never once been asked to touch it.
LINE = (
    "You've typed \"I'll refactor it later\" every Friday for three years. "
    "It's the only sentence my backspace has never touched."
)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


if __name__ == "__main__":
    write_entry()
