import os

RECIPE_TEXT = (
    "Burnt-Scallion Miso-Lime Ramen (1 pack instant noodles):\n"
    "Broth boost: 1 tsp oil, 2 minced garlic cloves, 1 tsp grated ginger, "
    "2 sliced scallion whites, 1 tbsp white miso, 1 tsp tahini, 1/2 seasoning "
    "packet, 1 tsp lime juice, 420 ml water.\n"
    "Protein: 100 g ground pork. Veg: 80 g baby bok choy, halved. Egg: 1 cold "
    "large egg. Toppings: scallion greens, 1 tbsp crushed roasted peanuts, "
    "1 tsp chili crisp, lime wedge.\n"
    "Steps: 1) Simmer egg in boiling water 6m30s (med-high); ice-bath 2m, "
    "peel, halve. 2) Sear pork in oil 3m (high) till crisp; stir garlic, "
    "ginger, scallion whites 45s (med). 3) Whisk miso, tahini, 1/2 packet, "
    "2 tbsp hot water in bowl. 4) Boil 420 ml water (high); cook noodles "
    "2m15s, adding bok choy last 45s. 5) Ladle broth into bowl, whisk, add "
    "noodles, lime, pork, egg, toppings.\n"
    "Variations: Sub 120 g torn oyster mushrooms + 1 tsp soy (vegan); swap "
    "pork for 100 g seared shrimp + 1 tsp butter.\n"
    "Tips: 1) Undercook noodles 45s so they stay springy. 2) Whisk miso "
    "off-heat. 3) Add peanuts last."
)


def emit_recipe() -> None:
    assert 1 <= len(RECIPE_TEXT) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE_TEXT)


if __name__ == "__main__":
    emit_recipe()
