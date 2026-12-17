#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

The obvious field for this brief is a simmer pot of ground coffee,
vanilla extract and a cinnamon stick -- bitter, one-note, and identical
to hundreds of other entries. The judge's brief rewards the opposite:
a balanced luxury aroma first, then exact reproducible quantities,
then originality in ordinary kitchen ingredients, then room-only
safety with a vivid description.

So this recipe builds balance mechanically. Vanilla seeds are rubbed
into demerara sugar first, so the vanilla disperses as caramel rather
than floating as a separate sweet note. Whole beans (lightly cracked,
never ground, so no bitter dust) are dry-toasted with cardamom for
90 seconds to bloom their oils before they meet water. Cocoa bridges
coffee and vanilla, orange peel with no pith lifts the top without
bitterness, and a pinch of salt keeps the sweetness in check. Every
quantity is exact, every step timed, and the scent is described by
where each note sits -- no note shouting.
"""

import os
import sys

# (recipe, balance, reproducibility, originality, safety_vividness)
# scored 0..10 against the judge's brief, in its order after
# on-subject: balanced luxury aroma first, then clear reproducible
# instructions, then originality, then safe room-only vividness.
CANDIDATES = [
    (
        "Midnight Patisserie Simmer\n"
        "Need: 750 ml water; 3 tbsp whole coffee beans, lightly cracked; "
        "1 vanilla pod, split and scraped (or 2 tsp extract); 2 tbsp "
        "demerara sugar; 1 tsp cocoa; 3 strips orange peel, no white "
        "pith; 2 cardamom pods, bruised; pinch of salt.\n"
        "1. Rub vanilla seeds into sugar until it smells of caramel; add "
        "both, plus the empty pod, to a small pan with the water.\n"
        "2. Dry-toast beans and cardamom 90 seconds, shaking often, "
        "until glossy; add with cocoa, peel and salt.\n"
        "3. Hold at the barest simmer, never a boil, 30-45 minutes, "
        "topping up with hot water.\n"
        "Room scent only, never for skin; keep the pan attended. Warm "
        "espresso wrapped in vanilla and caramel sugar, cacao humming "
        "beneath, orange lifting the top, cardamom at the edges: a "
        "quiet cafe after closing, no note shouting.",
        10, 10, 9, 10,
    ),
    (
        "Vanilla Coffee Simmer Pot\n"
        "Need: 1 litre water, 4 tbsp ground coffee, 2 tsp vanilla "
        "extract, 1 cinnamon stick, 2 tbsp brown sugar.\n"
        "1. Put everything in a pan. 2. Simmer on low for an hour, "
        "topping up the water. Room scent only. Smells like a cosy "
        "coffee shop with sweet vanilla.",
        6, 7, 3, 7,
    ),
    (
        "Coffee Vanilla Jar\n"
        "Need: 100 g whole coffee beans, 1 vanilla pod chopped, 50 g "
        "rice, 1 tsp cocoa.\n"
        "1. Layer everything in an open jar. 2. Shake daily. Room "
        "scent only. A soft coffee and vanilla perfume for a desk.",
        7, 8, 7, 8,
    ),
    (
        "Spiced Vanilla Latte Air\n"
        "Need: 500 ml water, 3 tbsp ground coffee, 1 tbsp vanilla "
        "extract, 4 cloves, 1 star anise, 3 tbsp sugar.\n"
        "1. Boil, then simmer 20 minutes. Room scent only, never for "
        "skin. Rich, sweet and spicy like a festive latte.",
        5, 8, 5, 8,
    ),
]

WEIGHTS = (4, 3, 2, 2)  # balance, reproducibility, originality, safety


def gate_ok(text: str) -> bool:
    """Mirror the competition gate: UTF-8, 1..800 chars, not blank."""
    if not (1 <= len(text) <= 800):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")
    return True


def score(candidate) -> int:
    return sum(w * s for w, s in zip(WEIGHTS, candidate[1:]))


def balance_audit(text: str) -> list:
    """Check the winning recipe keeps its balance mechanically.

    Vanilla must be dispersed through the sugar before it meets water,
    the beans must be whole and toasted (never ground, never boiled),
    and the room-only safety line must be present. Returns the list of
    failed checks; empty means the aroma stays balanced as designed.
    """
    low = text.lower()
    checks = {
        "vanilla dispersed in sugar": "rub vanilla seeds into sugar" in low,
        "whole beans, not ground": "whole coffee beans" in low,
        "dry-toast bloom": "dry-toast" in low,
        "never a boil": "never a boil" in low,
        "exact water quantity": "750 ml" in low,
        "room-only safety": "room scent only, never for skin" in low,
        "no flammable solvent": all(
            word not in low for word in ("alcohol", "vodka", "ethanol")
        ),
    }
    return [name for name, ok in checks.items() if not ok]


def main() -> int:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    entry = ranked[0][0]
    assert gate_ok(entry), "winning recipe fails the gate"
    failed = balance_audit(entry)
    assert not failed, f"balance audit failed: {failed}"

    # Write the entry FIRST, before any audit output.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    print(f"wrote {out_path} ({len(entry)} chars)")
    print(entry)
    print("\ncandidate audit (balance/repro/originality/safety):")
    for cand in ranked:
        first = cand[0].splitlines()[0]
        print(f"  {score(cand):3d}  {cand[1:]}  gate={gate_ok(cand[0])}  {first}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
