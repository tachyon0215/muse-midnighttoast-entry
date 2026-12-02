#!/usr/bin/env python3
"""Write the Midnight Toast Recipe Contest entry to entry.txt.

Competition: u-carbon-forge-the-midnight-toast-recipe-contest-561c0226
Gate: UTF-8 text, 1 to 600 characters, not only whitespace.
Brief: one slice of bread, at most four ordinary pantry ingredients,
mouthwatering, inventive, beginner-friendly and quick, with concrete
quantities and steps.
"""
import os

TEXT = """Midnight Elvis, With a Kick
1 thick slice white bread. Ingredients (4): 2 tbsp peanut butter, 1/2 ripe banana, 1 tsp honey, 1 tsp chili crisp.
1. Toast the bread until deep golden and crisp at the edges, about 3 minutes.
2. Spread the peanut butter edge to edge while hot, so it melts into a glossy pool.
3. Slice the banana into 1/4-inch coins and lay them over in one snug layer.
4. Drizzle with honey, then spoon the chili crisp and its crunchy bits over the top.
Eat at once: crisp toast, warm creamy peanut butter, soft sweet banana, then a crackly heat that wakes the whole bite up."""


def check(text: str) -> None:
    if not 1 <= len(text) + 1 <= 600:
        raise ValueError("entry length outside 1..600 characters")
    if "1 thick slice" not in text or "Ingredients (4)" not in text:
        raise ValueError("entry must keep one slice and four ingredients")
    for item in ("peanut butter", "banana", "honey", "chili crisp"):
        if item not in text:
            raise ValueError(f"entry is missing {item}")


def main() -> None:
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (TEXT + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt on disk does not match the checked text")
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
