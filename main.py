import os

# The keyboard confesses in its own voice. Everything a person types gets
# drafted honestly first -- and the backspace key is the one who reads it.
LINE = (
    "I confess: my backspace key has heard more of your true feelings "
    "than your therapist, your lawyer, and your group chat combined."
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
