"""One Perfect Dish: Rendang Sapi (West Sumatra).

Writes a single concrete Indonesian recipe to /output/entry.txt.
Gate: UTF-8 text, 1-1000 characters.
"""

import os

RECIPE = """RENDANG SAPI — West Sumatra's slow-braised beef in spiced coconut milk, dark and glossy, fragrant enough to fill the house.

Serves 4 · Prep 20 min · Cook 2½ hours

Ingredients: 1 kg beef chuck, cubed · 500 ml coconut milk · 2 lemongrass stalks, bruised · 3 kaffir lime leaves · 1 turmeric leaf · galangal, bruised · 2 tbsp tamarind water · 1 tbsp palm sugar · salt

Spice paste: 10 dried red chillies, soaked · 8 shallots · 5 garlic cloves · 3 cm ginger · 3 cm turmeric · 1 tsp coriander · ½ tsp cumin

1. Blend the paste smooth. Fry in a little oil over medium heat until fragrant and the oil separates, 5 minutes.
2. Add the beef, coconut milk, lemongrass, leaves and galangal. Bring to a gentle boil, then simmer uncovered on low.
3. Cook 2–2½ hours, stirring every 15 minutes, until the sauce thickens, darkens and clings to the beef in a glossy coat.
4. Stir in tamarind water, palm sugar and salt. It should taste rich, spicy and faintly sour. Rest 10 minutes and serve with warm rice."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars")


if __name__ == "__main__":
    main()
