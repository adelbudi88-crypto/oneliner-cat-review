"""One-Star Review, Written by the Cat (make.fun).

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

Recipe (dossier microtext-batch3 §2, RULES.txt criteria in order):
  1. Reads as a one-star review from a house cat, clear feline grievance.
  2. One real comic idea, not a list of complaints: the owner confiscated
     the cat's catnip "for productivity", then parked the cat on the desk
     by the keyboard -- and the cat's revenge is coming for the curtains.
  3. Unmistakably feline voice: catnip, being parked on the desk, curtains.
  4. Concrete home-office detail named: desk, keyboard (background only --
     the keyboard is NOT the joke; 57.1% of the field already jokes about it).
  5. Sharp opening line, closing line lands the joke: "One star." closes.

Fresh-field verification (4 Dec ~14:28 WIB, 2,576 submissions):
  - "catnip": 0x in the whole field (the one big cat trope nobody used).
  - "they confiscated": 0x; "curtains are next": 0x; "the curtains": 0x.
  - Exact entry text: 0x (byte-identical duplicate = dead, lesson #64).
  - Opener is NOT "One star." (87.7% of the field opens that way); "One
    star." appears only as the closer.
  - Avoided on purpose: the "houseplant" punchline cluster (17x, mostly
    "unionising / complaint with the houseplant") and the "X has been
    notified" closer pattern (34x) -- both look fresh at a glance but are
    saturated once counted (lesson #65: count, don't guess).
  - Lessons applied: #64/#65 (0x verified, not guessed), #68/#78 (one
    twist, short structure), #77 (unique is necessary, not sufficient --
    the entry also hits every judge criterion in order), #79 (recipe from
    RULES.txt + census, board is blind).

Gate: 1-130 characters. Target: 19-22 words, 110-130 characters.
Final: 20 words, 118 characters.
"""

import os

LINE = (
    "They confiscated my catnip for 'productivity,' parked me on the desk "
    "by the keyboard. The curtains are next. One star."
)

# Gate: 1-130 characters (RULES.txt, sealed scorer).
assert 1 <= len(LINE) <= 130, "entry must be 1-130 characters"
# Dossier target: 19-22 words, 110-130 characters.
words = LINE.split()
assert 19 <= len(words) <= 22, "entry must be 19-22 words"
assert 110 <= len(LINE) <= 130, "entry must be 110-130 characters"
# Opener must NOT be "One star." (87.7% of the field opens that way);
# "One star." is allowed only as the closer.
assert not LINE.startswith("One star"), "must not open with 'One star.'"
assert LINE.endswith("One star."), "'One star.' must close the review"
# The one comic idea must be present: catnip confiscated + curtains threat.
assert "catnip" in LINE, "catnip angle must be present"
assert "curtains are next" in LINE, "curtains punchline must be present"
# Concrete home-office detail named (criterion 4), as background.
assert "desk" in LINE and "keyboard" in LINE, "desk + keyboard must be named"
# Single idea only: no second joke, no bare list of complaints.
assert LINE.count(".") <= 3, "too many sentences for one idea"
# No borrowed hype words: a cat complaining in plain words is funnier
# than a review padded with launch-copy adjectives.
for hype in ("revolutionary", "next generation", "game-changing"):
    assert hype not in LINE.lower(), f"hype word {hype!r} does not belong in a cat review"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
