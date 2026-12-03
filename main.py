import os

TEXT = (
    "Sambal Butter Fried Rice\n"
    "300g day-old rice, chilled, clumps broken up: non-negotiable.\n"
    "Sauce: 1 Tbsp soy, 2 tsp kecap manis, 1 tsp fish sauce, 1/2 tsp sugar, 1/4 tsp pepper. "
    "Protein: 120g chicken thigh. Veg: 80g peas, 60g carrot, 3 spring onions. "
    "Egg: 2 beaten, salted. Aromatics: 4 garlic cloves, 2 shallots, 1 tsp ginger.\n"
    "1. Wok smoking, high heat, 1 Tbsp oil: egg 30 sec; remove. Chicken 3 min; remove.\n"
    "2. Medium-high: aromatics 45 sec; carrot 1 min, peas 30 sec.\n"
    "3. High heat: rice in a single layer, untouched 60 sec, toss 2 min.\n"
    "4. Sauce around hot edge, not on rice: caramelises. Toss 1 min; add egg, chicken, 30 sec.\n"
    "5. Off heat: 1 Tbsp sambal butter (butter+sambal), spring onions, 1 tsp crispy garlic oil. "
    "Smoky, separate grains.\n"
    "Variations: 1) Prawn: 120g prawns and 80g pineapple for chicken. "
    "2) Mushroom: 150g mushrooms, soy for fish sauce.\n"
    "Tips: 1) Dry rice only; fresh turns soggy. 2) No crowding; constant stirring stops smoke. "
    "3) Sauce last, little, at edge; grains fry, not boil."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
