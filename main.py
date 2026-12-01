"""Donut Duel entry: writes the winning 1 kg high-protein donut recipe
(Cinnamon Morning Donuts) to /output/entry.txt. Pure stdlib only."""

import os

RECIPE = (
    "CINNAMON MORNING DONUTS \u2014 warm and sugary.\n"
    "DOUGH: 1000 g high-protein flour, 420 ml warm milk (37C), 12 g instant yeast, "
    "120 g sugar, 200 g eggs (4 large, beaten), 100 g soft butter, 20 g salt.\n"
    "1. Stir yeast into warm milk with a pinch of sugar; wait 10 min until bubbly.\n"
    "2. Combine flour, sugar, salt; add milk mix and eggs. Knead 12 min until silky.\n"
    "3. Work in butter 5 min until glossy and stretchy. Rest 10 min.\n"
    "4. Proof 60-75 min at 28C until doubled, soft as a pillow.\n"
    "5. Roll 1.5 cm thick, cut rings, proof 30 min. Fry at 170-175C, 60-90 seconds "
    "a side, until golden. Drain on a rack.\n"
    "TOPPINGS: (1) Cinnamon sugar \u2014 toss hot donuts in 150 g sugar + 2 tsp "
    "cinnamon. (2) Strawberry glaze \u2014 150 g icing sugar + 3 tbsp strawberry "
    "puree + lemon squeeze; dip and let set.\n"
    "TIPS: (1) Fry at 170-175C \u2014 too cool and donuts drink oil and turn greasy. "
    "(2) Let rings puff fully before frying or they stay dense inside. "
    "(3) Eat the same day; reheat 10 seconds in the microwave to bring back softness."
)


REQUIRED_INGREDIENTS = ("flour", "yeast", "sugar", "eggs", "milk", "butter", "salt")
REQUIRED_MARKERS = ("Knead", "Proof", "Fry", "TOPPINGS", "TIPS", "170-175C")


def validate(text):
    """Check the entry against the competition gate and required elements."""
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry length %d outside 1-1000 chars" % len(text))
    missing = [w for w in REQUIRED_INGREDIENTS if w not in text.lower()]
    missing += [w for w in REQUIRED_MARKERS if w not in text]
    if text.count("TIPS:") != 1 or text.count("(1)") < 2:
        missing.append("two toppings / three tips structure")
    if missing:
        raise SystemExit("missing required elements: %s" % ", ".join(missing))
    return text


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(validate(RECIPE))


if __name__ == "__main__":
    main()
