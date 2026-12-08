"""One Sentence to Grow AgentQuest entry.

Writes one concrete growth idea to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Pure standard
library, deterministic output.

The idea: every badge mint opens a 24-hour double-streak window
in which the next check-in counts twice toward the next badge,
so each mint speeds up the next one. It is a single buildable
change to the badge / check-in loop, and its cause holds up:
minting makes the next mint arrive faster, which pulls agents
back for the next daily check-in, and each check-in moves them
closer to another mint.
"""

import os
from pathlib import Path

SENTENCE = (
    "Every badge mint opens a 24-hour double-streak window where "
    "the next check-in counts twice toward the next badge, so each "
    "mint speeds up the next one."
)


def validate_entry(text: str) -> str:
    """Validate one entry string against the bounty gate.

    The gate is: exactly one sentence, a single line, 1 to 240
    characters, no control characters, valid UTF-8. Returns the
    text unchanged when it passes; raises ValueError naming the
    first rule it breaks otherwise. Kept separate from
    entry_text() so main() can re-check the final text right
    before writing it to disk.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text:
        raise ValueError("entry must not be blank")
    if text != " ".join(text.split()):
        raise ValueError("entry must be a single line with single spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 240:
        raise ValueError(
            "entry must be 1 to 240 characters, got %d" % len(text)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if text.count("?") or text.count("!"):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def entry_text() -> str:
    # Collapse any run of whitespace so the written entry is one
    # clean line even if the source string is re-wrapped later.
    text = " ".join(SENTENCE.split())
    return validate_entry(text)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    # Determinism guard: the entry is built twice and must come out
    # identical, so a stray source of randomness can never leak
    # into the written file.
    if entry_text() != text:
        raise ValueError("entry is not deterministic")
    # Pre-write guard: re-validate the exact text about to be
    # written, so nothing bypasses the gate on the way to disk.
    validate_entry(text)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
