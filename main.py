"""Funniest one-line excuse for forgetting a birthday.

Draft thinking: the excuse should reframe lateness as a deliberate
gift, with total confidence and zero apology. "Fashionably late"
and "plot twist" give it a smug narrator voice. The final twist
should admit there is no gift at all, which is the real confession.
"""

import os

# Final: parenthetical admits the text is the gift, and there is none.
LINE = (
    "I didn't forget your birthday — I gave everyone else a head "
    "start so mine would arrive fashionably late, like a plot "
    "twist. You're welcome. (The gift is this text. The twist is "
    "there's no gift.)"
)

MAX_CHARS = 200


def main() -> None:
    # Normalize whitespace so the excuse lands as one smug line.
    line = " ".join(LINE.split())
    assert 0 < len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, limit {MAX_CHARS}"
    )
    assert "\n" not in line, "entry must stay on a single line"
    assert line == line.strip(), "entry must not have edge whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    print(f"{len(line)}/{MAX_CHARS} chars: {line}")


if __name__ == "__main__":
    main()
