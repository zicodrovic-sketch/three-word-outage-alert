"""Three-word production outage alert for make.fun.

Writes the entry line to /output/entry.txt when that directory is
available (the make.fun harness), otherwise to ./entry.txt locally.
"""

# The joke: the liveness probes themselves became the outage, so the
# parenthetical reads like a coroner's verdict instead of an explanation.
ENTRY = "Health Checks Fatal (cause of death: wellness)"


def output_path():
    """Prefer the harness output dir; fall back to the current directory."""
    from pathlib import Path

    harness = Path("/output")
    if harness.is_dir():
        return harness / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    # Sanity: exactly three words before the parenthetical, <= 140 chars.
    head = ENTRY.split("(", 1)[0].strip()
    assert len(head.split()) == 3, head
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    output_path().write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
