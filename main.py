"""Write one funny excuse for wearing pajamas all day.

The grader runs this program and reads /output/entry.txt. The text must be
exactly one line of 1 to 200 characters, so the excuse is kept as a single
constant and written with one trailing newline.
"""

from pathlib import Path

EXCUSE = (
    "I can't change yet: my pajamas entered witness protection after "
    "seeing me before coffee, and moving them would blow their cover."
)


def output_path() -> Path:
    """Return the grader output path, falling back to a local folder."""
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
