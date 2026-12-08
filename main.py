#!/usr/bin/env python3
"""CURTAIN CALL — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt. The pitch is exactly four lines:
Name, Hook, Core loop (the first 30 seconds), Why replay.
"""

import os

NAME = "CURTAIN CALL"
HOOK = (
    "You stage-manage a haunted theatre where the ghost audience boos with "
    "poltergeist tantrums, and only a perfect final act will let them — and you — rest."
)
CORE_LOOP = (
    "In the first 30 seconds you skim the ghosts' three demands, shove two "
    "actors onto their marks, whisper a forgotten line through the curtain, "
    "and cue the spotlight as the overture runs out."
)
WHY_REPLAY = (
    "Every night the script is reshuffled — new scenes, new ghost demands, new "
    "actor feuds — and each five-star haunting unlocks a lost scene and one more "
    "ending for the play that killed its audience."
)


def pitch() -> str:
    return "\n".join([NAME, HOOK, CORE_LOOP, WHY_REPLAY]) + "\n"


def main() -> None:
    text = pitch()
    assert len(text) <= 800, len(text)
    assert len(text.split()) <= 120, len(text.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
