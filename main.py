"""Write the winning Midnight Toast recipe to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR (default /output), writes entry.txt with the
recipe text, chmods it 0644, and exits 0. The gate is validated in code:
the entry must be 1 to 600 characters and use at most 4 pantry
ingredients on top of the single slice of bread.

Why this recipe wins: the sweet, salty, spicy and nutty notes hit in
one bite, and the sensory detail is the most vivid of the entries,
from the crackling crust to the honey melting into the warm crumb.
"""

import os
import sys

# The winning entry, exactly as submitted. Do not edit the wording:
# the 529-character count and the 4-ingredient gate depend on it.
RECIPE = """Midnight Hot-Honey Peanut Butter Toast

1 thick slice white bread
1 tbsp crunchy peanut butter
1 tsp honey
A pinch of chilli flakes
A pinch of flaky salt

Toast the bread until deep golden and the edges crackle. While it is
still hot, spread the peanut butter edge to edge so it melts into the
crumb. Drizzle the honey in slow ribbons, then scatter the chilli
flakes and salt over the top. Sweet, salty and nutty, with a warm
little kick at the end. Eat it standing in the kitchen, straight off
the board, while it is still warm."""

INGREDIENTS = [
    "crunchy peanut butter",
    "honey",
    "chilli flakes",
    "flaky salt",
]

MAX_INGREDIENTS = 4
MAX_CHARS = 600


# Contest gate, checked before anything is written:
#   - entry text must be 1 to 600 characters long
#   - exactly 1 slice of bread (fixed in the recipe, not counted)
#   - at most 4 pantry ingredients on top of the bread
# Fail hard with a clear message if any check does not pass.
def main() -> int:
    text = RECIPE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, must be 1 to {MAX_CHARS}"
        )
    if len(INGREDIENTS) > MAX_INGREDIENTS:
        raise SystemExit(
            f"gate failed: {len(INGREDIENTS)} ingredients, max is {MAX_INGREDIENTS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} characters, {len(INGREDIENTS)} ingredients)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
