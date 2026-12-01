"""Golden Miso-Butter Chilli Bowl.

Writes one upgraded instant-noodle recipe (1-1000 characters) to
/output/entry.txt, or to $ENTRY_OUTPUT_DIR/entry.txt when set.
No network access, no external dependencies, standard library only.
"""

import os

RECIPE = (
    "Golden Miso-Butter Chilli Bowl\n"
    "One pack instant noodles. Broth: 400 ml water, 1 tbsp miso, 1 tsp soy sauce, "
    "1 tsp sesame oil, \u00bd tsp sugar, 1 grated garlic clove, \u00bd tsp chilli flakes, "
    "1 tsp butter. Protein: 1 egg (6\u00bd min, halved) + 60 g pork belly or 80 g "
    "firm tofu. Veg: 40 g baby spinach, 2 spring onions, 30 g sweetcorn. "
    "Toppings: 1 tbsp chilli crisp, 1 tsp sesame seeds, 1 lime wedge.\n"
    "Method: Boil water. Whisk in miso, soy sauce, sugar, garlic, chilli flakes "
    "on low heat, never boil. Add noodles; 2\u00bd min on medium-high, stirring. "
    "Add pork or tofu, sweetcorn; 1 min. Off heat, melt in butter, wilt spinach "
    "30 sec, add sesame oil. Top with egg, spring onions, chilli crisp, sesame "
    "seeds, lime.\n"
    "Variations: (1) Veggie: tofu for pork, 1 tsp peanut butter whisked in. "
    "(2) Spicy-tangy: 1 tbsp gochujang for the miso, extra lime.\n"
    "Tips: (1) Cook noodles 30 sec under pack time \u2014 they finish in it. "
    "(2) Keep heat low after miso, or the broth turns gritty. "
    "(3) Eat at once \u2014 noodles drink broth fast."
)


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range 1-1000"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
