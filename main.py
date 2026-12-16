"""2 AM three-ingredient snack, picked from 20 variants (see VARIANTS.md
in the working entry folder): taste/craving, pantry realism, speed and
cleanup, half-awake clarity, charm. Winner: crispy peanut-butter banana
melt - exactly 3 pantry ingredients, one dry pan, no hidden butter/oil.
"""
import os

ENTRY = 'Crispy Peanut-Butter Banana Melt (4 minutes)\nIngredients (exactly 3): 2 slices bread, 2 tbsp peanut butter, 1 ripe banana.\n1. Toast the bread in a dry pan until crisp on one side.\n2. Spread peanut butter thickly on the crisp sides, cover one slice with banana coins, and close the sandwich.\n3. Back in the pan on low, press gently and flip once, until golden outside, the peanut butter oozes, and the banana turns jammy and caramel-sweet.\nEat hot from the pan: salty, sweet, crunchy, molten. No butter, no plate to wash.'
MAX_CHARS = 600

def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.strip(), "not only whitespace"
    assert "exactly 3" in text
    for ingredient in ("bread", "peanut butter", "banana"):
        assert ingredient in text.lower(), ingredient
    return text

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())

if __name__ == "__main__":
    main()
