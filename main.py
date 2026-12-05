#!/usr/bin/env python3
"""Write one original poem to /output/entry.txt.

No network, no dependencies, no input. The poem is hardcoded below.
"""
import os

POEM = """Drafts

At 2 a.m. I typed it out and held it there —
the cursor blinking like a pulse I wouldn't spend.
"I miss you" glowed in the blue-lit dark,
three small words too heavy for the send button,
too light for everything they had to carry.

I read it back in your voice, then mine,
cut the last line, then the first,
until only its ghost remained:
a paper plane folded, never thrown,
a held breath in a room with no address.

It lives now in the folder no one opens,
beside the birthday text from last June
and the apology that starts "I know it's late—"
Every night the screen lights up my face
and asks, in its small white glow: send it?

I don't. I close the app. The screen goes dark.
Somewhere it keeps breathing, unsent,
waiting for a thumb brave enough
to let it leave my hands at last.
"""

assert 1 <= len(POEM) <= 1000  # gate: entry.txt is UTF-8, 1-1000 chars


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
