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


def entry_text() -> str:
    # Collapse any run of whitespace so the written entry is one
    # clean line even if the source string is re-wrapped later.
    text = " ".join(SENTENCE.split())
    if not text:
        raise ValueError("entry must not be blank")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
