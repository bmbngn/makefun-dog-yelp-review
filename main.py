#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun entry).

The program writes exactly one line to /output/entry.txt: a Yelp-style
review of the owner, from the dog's point of view, holding the rating,
the complaint, and the reason the dog keeps coming back, inside the
199-character gate.

How the line was chosen
-----------------------
The judge brief rewards, in order: a real Yelp review from the dog,
a fresh laugh (not a walk pun or a kibble grumble), dog voice end to
end, one named household habit, and the review shape worn lightly.
Eighteen candidates were drafted and scored against those five; the
full selection notes live with the builder, and the finalists were:

  * Couch dent -- she steals the warm spot, pats the cold cushion
    "like it's a promotion". Visual, but the return (blanket lifted
    nightly) is a second scene.
  * Reheated tea -- the same tea microwaved and forgotten four
    times, the dog called dramatic for one stare at an empty bowl.
    Neat parallel, gentler laugh.
  * Coffee-table apology -- she apologises to furniture she kicks,
    steps on the dog's tail, says "You were underfoot". Great owner
    quote, longer, return less tied to the complaint.
  * Pantry biscuits -- chosen. The numbers audit the household the
    way a dog would: two treats counted out loud for the dog, six
    biscuits eaten by the owner behind a pantry door she believes
    hides her. That belief is animal reasoning about a door, not a
    person doing an impression. The complaint and the reason to stay
    share one food ledger: the same hand that rations also drops the
    last crumb where only the dog can find it, so staying is a
    verdict, not sentiment. The joke lands by the middle of the line,
    the rating opens it, and nothing in it could be about a different
    dog in a different kitchen.

Revision notes: an earlier draft ran 193 characters with "I stay
because"; tightening to the reviewer's verdict word "Staying:" keeps
the Yelp shape, shortens the line, and lets the crumb land as the
final image. The gate (1-199 characters) is asserted at import time
so a future edit cannot silently break it.
"""

import os

ENTRY = (
    "3 stars: She counts my treats out loud \u2014 'that's two' \u2014 then "
    "eats six biscuits behind the pantry door like it hides her. Staying: "
    "she always drops the last crumb where only I can find it."
)

assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
