"""Luxury Vanilla Coffee Room Scent Recipe - program/v1 entry.

Writes one English recipe text to /output/entry.txt
(fallback: ./output/entry.txt). Pure stdlib only.
"""
import os

RECIPE = """Velvet Vanilla-Coffee Room Simmer

Ingredients: 600ml water; 18g whole coffee beans, cracked; 1 vanilla pod (3g), split/scraped (or 5ml extract); 8g cocoa nibs; 6g jasmine rice; 4g dark brown sugar; 2 cardamom pods, crushed; 3g orange peel, no pith; 1g sea salt; 2ml honey.

Method: 1) Dry-toast rice 90s on medium until golden. 2) Add all to a small pan; heat to 85°C, never boil. 3) Hold 75-80°C, simmer uncovered 45min; add 100ml hot water at 25min. 4) Rest 5min; leave warm pot in room. Reheat once, 75°C/20min, to refresh.

Safety: Room scent only - never on skin or to drink; keep unattended from children/pets.

Scent: Espresso melted into creamy vanilla, toasted rice and cocoa, with orange-cardamom sparkle - a hushed luxury cafe in cashmere.
"""


def main():
    text = RECIPE.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
