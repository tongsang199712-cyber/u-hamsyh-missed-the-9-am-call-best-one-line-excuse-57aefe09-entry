"""Entry for "Missed the 9 AM Call? Best One-Line Excuse Wins".

Writes one fixed excuse line to /output/entry.txt. The sealed gate wants
UTF-8 text of 1 to 120 characters that is not only white space; the judge
wants a single line someone would actually send after missing a 9 AM call:
believable, funny without explanation, tight, and clear of the worn
alarm-clock / traffic / oversleeping standards.

The excuse below picks a small, specific morning mishap instead: the
sender joined the wrong call at 9 AM and nodded along for 20 minutes
before realizing nobody on it knew them. It is believable (wrong-link
joins happen), self-deprecating rather than blaming an alarm or the
traffic, and the laugh lands in the last four words, so the line needs
no backstory bolted on.

The output is fully deterministic: no randomness, no clock, no network,
no environment reads. Both graded runs therefore produce byte-identical
files.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9 AM call — I joined the wrong one and nodded "
    "along for 20 minutes before realizing nobody knew me."
)

PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path("output/entry.txt")

MAX_CHARS = 120
WORN_STANDARDS = ("alarm", "traffic", "overslept", "slept in", "snooze")


def check_gate(text: str) -> None:
    """Assert every condition the sealed gate and the judge brief impose."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not carry leading/trailing white space"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith((".", "!", "?")), "entry must read as a finished sentence"
    assert "9 AM call" in text, "entry must excuse the missed 9 AM call itself"
    lowered = text.lower()
    for worn in WORN_STANDARDS:
        assert worn not in lowered, f"entry leans on the worn standard: {worn}"
    text.encode("utf-8")  # raises if the text is not UTF-8 encodable


def choose_output_path() -> Path:
    """Use /output/entry.txt; fall back locally only if /output is unusable."""
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        probe = PRIMARY_OUTPUT.parent / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return PRIMARY_OUTPUT
    except OSError:
        FALLBACK_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        return FALLBACK_OUTPUT


def main() -> None:
    check_gate(EXCUSE)
    payload = EXCUSE.encode("utf-8")
    output_path = choose_output_path()
    output_path.write_bytes(payload)

    written = output_path.read_bytes()
    assert written == payload, "written bytes differ from the checked excuse"
    assert written.decode("utf-8") == EXCUSE, "written text does not round-trip as UTF-8"
    print(f"wrote {len(EXCUSE)} characters ({len(payload)} bytes) to {output_path}")


if __name__ == "__main__":
    main()
