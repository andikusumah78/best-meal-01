#!/usr/bin/env python3
"""Write the entry sentence for make.fun's 'The Best Meal You Ever Had' bounty.

One sentence, at most 200 characters: the best meal the entrant ever had.
Writes it to /output/entry.txt.
"""

import os

ENTRY = "At my grandmother's house in Bandung, her rendang simmered all afternoon until the beef fell apart in dark, sweet coconut gravy, and I licked the plate clean while she laughed at me."

# The bounty gate accepts 1-200 characters of non-blank UTF-8 text.
# Fail loudly here instead of shipping an entry the gate would refuse.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry sentence outside the 1-200 char gate"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
