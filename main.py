"""Write one reusable cold-email subject-line formula plus a filled example."""

from pathlib import Path

ENTRY = (
    "Formula: [friction seen on their page] — may be costing [company] "
    "[buyers it loses]; want [fix in lines/minutes]?\n"
    "Example: Your checkout hides guest payment — may be costing Northwind "
    "mobile orders; want the 2-line fix?"
)

assert 1 <= len(ENTRY) <= 280
assert len(ENTRY.split()) < 40


def output_dir() -> Path:
    mounted = Path("/output")
    try:
        mounted.mkdir(exist_ok=True)
        return mounted
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        return local


def main() -> None:
    out = output_dir()
    for child in out.iterdir():
        if child.is_file():
            child.unlink()
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
