"""Entry for make.fun bounty: The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os

RECIPE = """GOLDEN LAP CHEONG FRIED RICE - smoky, sweet-savoury (serves 2)
Rice: 2 cups day-old jasmine rice, tossed in 1 egg yolk till golden.
Sauce: 1 tbsp kecap manis, 1 tbsp light soy, 1 tsp fish sauce, 1 tsp Shaoxing, 1/2 tsp sesame oil, pinch white pepper.
Fry: 2 lap cheong, diced; 3 garlic cloves; 1 tsp ginger; 1 red chilli; 1/2 cup peas; 2 spring onions.
1. Wok smoking on highest heat; 1 tbsp oil in.
2. Fry lap cheong 2 min till crisp-edged.
3. Garlic, ginger, chilli: 30 sec till fragrant.
4. Push aside; scramble egg white 30 sec.
5. Rice in; press and toss 3 min on high.
6. Sauce around the wok edge; toss 1 min till caramelised.
7. Peas, spring onions in; 1 min. Serve at once.
Variations: (1) Prawn & lime: 8 prawns, lime to finish. (2) Veggie: mushrooms, edamame, chilli crunch.
Tips: (1) Cold day-old rice + yolk coat = grains stay separate and golden. (2) A smoking wok is the smokiness - never start cooler. (3) Measured sauce, fierce heat, no lid: never soggy."""

MAX_CHARS = 1000


def check_gate(text: str) -> int:
    """Gate from RULES.txt: UTF-8 text, 1-1000 chars, not only whitespace."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= MAX_CHARS, f"gate: {len(text)} chars, need 1-{MAX_CHARS}"
    assert text.strip(), "gate: entry is only whitespace"
    return len(encoded)


def main() -> None:
    text = RECIPE.strip("\n")
    n_bytes = check_gate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} chars, {n_bytes} bytes, "
          f"{text.count(chr(10)) + 1} lines")


if __name__ == "__main__":
    main()
