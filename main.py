"""Write the one-line snooze excuse entry."""

import os
from pathlib import Path

LINE = (
    "Five more minutes, please, alarm — I was just promoted to CEO of this "
    "dream, and waking up now would mean quitting before I find my office."
)


def resolve_output_path():
    """Return the output path, honoring environment overrides."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return Path(entry_output)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    default = Path("/output/entry.txt")
    try:
        default.parent.mkdir(parents=True, exist_ok=True)
        if os.access(default.parent, os.W_OK):
            return default
    except OSError:
        pass
    return Path("./output/entry.txt")


def write_entry(path=None):
    """Write LINE plus a trailing newline to path and return the path."""
    target = Path(path) if path is not None else resolve_output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
