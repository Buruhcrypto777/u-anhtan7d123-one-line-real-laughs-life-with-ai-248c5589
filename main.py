"""The 3 A.M. Town Crier.

A one-line entry for the make.fun bounty about daily life with AI
assistants. The joke is built on a small, familiar betrayal: you lower
your voice in the middle of the night precisely so the house stays
asleep, and the assistant -- which has no sense of occasion and no
volume knob tied to your whisper -- announces its answer to the whole
room. The comedy editor's ideal is a recognisable moment with a turn
that lands in a single reading, so the line keeps the setup quiet and
lets the final image do the shouting.

Running this module writes the line, followed by a trailing newline,
to ``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (``/output`` by default). Pure standard library,
fully deterministic: the same line every run, no randomness, no input.
"""

import os
from pathlib import Path

LINE = (
    "I whispered to my assistant at 3 a.m. so I wouldn't wake anyone, "
    "and it answered at full volume like a town crier."
)


def main() -> None:
    # The bounty gate allows a single UTF-8 line of 1-140 characters;
    # fail loudly rather than ever writing an entry that breaks it.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
