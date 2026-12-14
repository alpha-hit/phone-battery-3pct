#!/usr/bin/env python3
"""What your phone battery really thinks of you, at 3%.

One line, 25 words or fewer, in the voice of a phone battery down to its
last 3%, summing up every choice that led here. The battery is a deadpan
witness to the whole day: one specific ordinary-week detail does the work,
with no explaining, no stacked complaints and no shock.

Three original candidates were drafted in-session:

A. CHOSEN, the sunset documentarian:
   "I'm at 3% because you filmed the whole sunset for people who weren't
   there, then asked me for directions home from your own street."
   Sharpest because the verdict is a single causal chain the reader has
   lived: the battery was spent performing the day for absent people, and
   the last of it is demanded for the one journey the owner should know
   by heart. The twist lands on the final three words, "your own street",
   and every earlier word earns it -- filming, absent audience, directions.

B. REJECTED, the charger sightings:
   "Three percent left: you ignored six charger sightings to watch a
   stranger review airport sandwiches you'd never buy."
   Specific and relatable doomscrolling, but it reads as a complaint list
   (ignored chargers, pointless video) rather than one verdict, and the
   sandwich detail is funny without indicting the owner's whole day.

C. REJECTED, the recipe screenshots:
   "I'm dying at 3% after 47 screenshots of a recipe you'll order as
   takeaway anyway."
   Tightest of the three and instantly recognisable, but screenshots of a
   recipe is a well-worn phone joke, and "anyway" explains the punchline
   instead of letting a final image land it.

The program is deterministic and standard-library only. It prints the one
line and, when MAKEFUN_OUTPUT_DIR is set, writes it to entry.txt there;
otherwise it writes ./entry.txt beside the working directory, matching the
grader's /output/entry.txt contract either way.
"""

import hashlib
import os
import sys

ENTRY = (
    "I'm at 3% because you filmed the whole sunset for people who "
    "weren't there, then asked me for directions home from your own street."
)

# Pinned shape of the chosen line: 24 words, 131 characters, 131 UTF-8
# bytes (plain ASCII), exactly one line and one sentence.
EXPECTED_WORDS = 24
EXPECTED_CHARS = 131
EXPECTED_BYTES = 131
EXPECTED_SHA256 = (
    "64569932eb97eb80217ffd13048653fc280fdd623064dd16eb1ef11e180f4ce9"
)

# The beats must arrive in this order, punchline last: the charge, the
# waste, the absent audience, the demand, the owner's own street.
BEATS = (
    "I'm at 3%",
    "you filmed the whole sunset",
    "for people who weren't there",
    "asked me for directions home",
    "from your own street.",
)

# Generic low-battery filler and stacked-complaint language stay out.
BANNED = (
    "please charge",
    "plug me in",
    "low battery",
    "i'm tired",
    "you never charge",
    "screen time",
    "doomscroll",
    "tiktok",
    "sorry",
    "goodbye",
    "as an ai",
    "charger",
)


def check(entry):
    """Raise AssertionError unless the entry keeps its required shape."""
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert entry == entry.strip(), "no stray surrounding whitespace"
    assert 1 <= len(entry) <= 200, "gate allows 1 to 200 characters"
    assert len(entry.split()) <= 25, "brief allows 25 words or fewer"
    assert len(entry.split()) == EXPECTED_WORDS, "word count drifted"
    assert len(entry) == EXPECTED_CHARS, "character count drifted"
    assert len(entry.encode("utf-8")) == EXPECTED_BYTES, "byte count drifted"
    digest = hashlib.sha256((entry + "\n").encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "entry checksum drifted"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence"
    lowered = entry.lower()
    for phrase in BANNED:
        assert phrase not in lowered, "banned phrase present: " + phrase
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert len(set(positions)) == len(BEATS), "beats must be distinct"
    # Voice gates: the battery speaks first, judges second, and the
    # owner's own street is saved for the very end.
    assert entry.startswith("I'm at 3% because you")
    assert entry.count("3%") == 1, "the charge is stated once"
    assert entry.count("sunset") == 1, "one specific detail, used once"
    assert entry.endswith("your own street."), "punchline must come last"


def main():
    check(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        assert handle.read() == payload, "read-back must be byte-exact"
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
