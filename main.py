#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Card.

Writes one recipe card for a late-night dish built from pantry staples
to /output/entry.txt and prints it.
"""

import os

CARD = """SMOKY CHICKPEA & TOMATO TOAST
Serves 1 - 12 minutes - one pan

INGREDIENTS
- 1 tin (400g) chickpeas, drained
- 1 tin (400g) chopped tomatoes
- 1 small onion, finely diced
- 2 garlic cloves, sliced
- 1 tsp smoked paprika + 1/2 tsp cumin
- 1 tbsp oil, 1 tsp sugar, salt
- 2 slices bread, 1 egg, butter

METHOD
1. Fry onion in oil on medium heat 3 min till soft.
2. Add garlic, paprika, cumin; stir 30 sec.
3. Pour in tomatoes, sugar, pinch salt; simmer 5 min till thick.
4. Stir in chickpeas; cook 2 min more.
5. Toast bread, butter it, spoon the stew over.
6. Fry egg in same pan; lay on top.

PRO TIP: A splash of vinegar or lemon juice at the end wakes flat tomatoes up - without it the pan tastes tired.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)
    print(CARD, end="")


if __name__ == "__main__":
    main()
