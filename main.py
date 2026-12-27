#!/usr/bin/env python3
"""One-sentence excuse from a broken umbrella, written to /output/entry.txt.

Commentary (how the line was chosen):
1. Brief: first-person umbrella, shameless yet almost reasonable, one sentence.
2. Benchmark set before drafting: <=75 characters, >=3 concrete specifics,
   and the punchline word must be the final word of the sentence.
3. Pass 1 drafted 14 original candidates across premises: cheap purchase,
   overtime, union, villain, divorce, resignation, blame-the-owner, drama.
4. Pass 1 scoring weighed premise (shameless/almost-reasonable) and punchline
   landing, plus a point per tagged specific detail, capped at four.
5. Pass 2 revised the leaders: the receipt line gained an explicit "flipped"
   (the brief's failure mode) and the white-shirt line was trimmed under 75.
6. The receipt premise won because it blames the owner's £4 purchase, which
   sounds reasonable for half a second, and "receipt" lands last, unexplained.
7. Runners-up (overtime pay, union) were funny but needed a beat more setup;
   the winner needs none, so it stays the single untied top score.
"""

from pathlib import Path

# (text, specifics, premise_score, punchline_score)
# Every candidate: one sentence, <=75 chars, >=3 specifics, punchline last.
CANDIDATES = [
    ("You paid £4 at a petrol station, so I flipped—the gust read my receipt.",
     ("£4", "petrol station", "gust", "receipt"), 9, 9),
    ("I survived drizzle for £4, but that sideways gust demanded overtime pay.",
     ("drizzle", "£4", "sideways gust", "overtime pay"), 8, 8),
    ("Sorry, the 7:12 train, sideways rain, and your tote formed a union.",
     ("7:12 train", "sideways rain", "tote", "union"), 8, 7),
    ("I flipped at the 8:47 bus because your wet socks needed a villain.",
     ("8:47 bus", "wet socks", "villain"), 7, 8),
    ("That gust, gutter, and your sprint made my ribs file for divorce.",
     ("gust", "gutter", "sprint", "divorce"), 7, 7),
    ("One gust, your inside-out pocket, and a passing taxi — I resigned.",
     ("gust", "inside-out pocket", "passing taxi", "resigned"), 7, 7),
    ("I snapped because three ribs, one gust, and your sprint disagreed.",
     ("three ribs", "gust", "sprint", "disagreed"), 6, 7),
    ("You held me one-handed, texting Mum, under that bus spray.",
     ("one-handed", "texting Mum", "bus spray"), 7, 6),
    ("I flipped: your white shirt, 9am interview, wet socks, pure drama.",
     ("white shirt", "9am interview", "wet socks", "drama"), 6, 6),
    ("I broke because your new shoes, dry laptop, and dignity asked too much.",
     ("new shoes", "dry laptop", "dignity", "too much"), 6, 6),
    ("That gust offered freedom, your puddle offered wet socks, I chose drama.",
     ("gust", "puddle", "wet socks", "drama"), 6, 7),
    ("You bought me at a petrol station; the storm read my receipt.",
     ("petrol station", "storm", "receipt"), 8, 8),
    ("I flipped because your cheap coffee, wet cuffs, and deadline outranked me.",
     ("cheap coffee", "wet cuffs", "deadline", "outranked me"), 6, 6),
    ("Sorry, that corner gust, bus spray, and your sprint exceeded my contract.",
     ("corner gust", "bus spray", "sprint", "contract"), 7, 6),
]


def score(candidate):
    text, specifics, premise, punchline = candidate
    return premise + punchline + min(len(specifics), 4)


def check(candidate):
    text, specifics, _premise, _punchline = candidate
    assert len(text) <= 75, text
    assert len(specifics) >= 3, text
    # One sentence: exactly one terminal full stop, no other sentence marks.
    assert text.endswith(".") and text.count(".") == 1, text
    assert "!" not in text and "?" not in text and "\n" not in text, text
    # Every tagged specific actually appears, and the last one is the
    # punchline: it must end the sentence (before the full stop).
    for specific in specifics:
        assert specific in text, (specific, text)
    assert text[:-1].endswith(specifics[-1]), text


def main():
    assert len(CANDIDATES) >= 12
    for candidate in CANDIDATES:
        check(candidate)
    scores = [score(candidate) for candidate in CANDIDATES]
    best = max(scores)
    assert scores.count(best) == 1, "winner must be untied"
    winner = CANDIDATES[scores.index(best)][0]
    # First-person umbrella voice.
    assert " I " in f" {winner} " or winner.startswith("I "), winner
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(winner, encoding="utf-8")


if __name__ == "__main__":
    main()
