"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single forecast line (max 140 chars) to the grader output file.
Output resolution order:
  1. $ENTRY_OUT (file or directory)
  2. $MAKEFUN_OUTPUT_DIR (directory)
  3. /output/entry.txt
  4. ./entry.txt (last resort)
"""

import os
import sys

FORECAST_LINE = (
    "In March 2027 the supermarket re-prices eggs while you queue, "
    "and the man behind you mutters: "
    "'My paycheck expires before my groceries do.'"
)


def resolve_target():
    """Pick the output path following the resolver chain above."""
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        if os.path.isdir(explicit):
            return os.path.join(explicit, "entry.txt")
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def emit_line(path):
    """Write the forecast byte-identically, creating parents as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(FORECAST_LINE)


def check_forecast_shape(line):
    """Guard the bounty constraint: one line, at most 140 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("forecast must be a single line")
    if len(line) > 140:
        raise ValueError("forecast exceeds 140 characters")
    return len(line)


def main():
    check_forecast_shape(FORECAST_LINE)
    target = resolve_target()
    try:
        emit_line(target)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        emit_line(fallback)
        target = fallback
    sys.stdout.write(FORECAST_LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
