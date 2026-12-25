ALLERGENS = {
    "milk": ["paneer", "butter", "cream", "yogurt", "cheese", "milk", "ghee"],
    "peanut": ["peanut", "groundnut oil"],
    "tree nut": ["cashew", "almond", "walnut", "pistachio"],
    "gluten": ["wheat", "maida", "bread", "pasta", "soy sauce"],
    "soy": ["tofu", "soy sauce", "soya"],
    "egg": ["egg", "mayonnaise"],
    "shellfish": ["prawn", "shrimp", "crab"],
    "sesame": ["sesame", "tahini"],
}
SUBSTITUTIONS = {"butter": "oil", "cream": "coconut milk", "paneer": "tofu (check soy)",
                 "maida": "rice flour", "peanut": "roasted chana", "egg": "flax gel",
                 "milk": "oat milk", "ghee": "mustard oil", "cheese": "nutritional yeast"}
MENU = {
    "Butter Chicken": ["chicken", "tomato", "butter", "cream", "cashew"],
    "Paneer Tikka": ["paneer", "yogurt", "capsicum", "mustard oil"],
    "Hakka Noodles": ["maida", "egg", "soy sauce", "sesame", "cabbage"],
    "Prawn Curry": ["prawn", "coconut milk", "tomato", "rice"],
    "Dal Tadka + Rice": ["dal", "ghee", "garlic", "rice"],
    "Sprout Chaat": ["sprouts", "peanut", "onion", "lemon", "amchur"],
    "Tofu Stir-fry": ["tofu", "soy sauce", "sesame", "broccoli"],
    "Fruit Bowl": ["apple", "banana", "papaya", "mint"],
}
DINERS = {"Aarav (milk, peanut)": ["milk", "peanut"],
          "Meera (gluten, soy)": ["gluten", "soy"],
          "Kabir (shellfish, egg, sesame)": ["shellfish", "egg", "sesame"]}

def dish_allergens(ingredients):
    found = {}
    for allergen, triggers in ALLERGENS.items():
        hits = [i for i in ingredients if any(t in i for t in triggers)]
        if hits: found[allergen] = hits
    return found

def main():
    for diner, avoid in DINERS.items():
        print(f"{diner}:")
        for dish, ingredients in MENU.items():
            found = dish_allergens(ingredients)
            blocked = {a: h for a, h in found.items() if a in avoid}
            if not blocked:
                print(f"   SAFE    {dish}")
            else:
                reasons = "; ".join(f"{a} via {', '.join(h)}" for a, h in blocked.items())
                swaps = [f"{i}->{SUBSTITUTIONS[i]}" for hits in blocked.values()
                         for i in hits if i in SUBSTITUTIONS]
                swap_text = f" | fix: {', '.join(swaps)}" if swaps else " | no easy fix"
                print(f"   AVOID   {dish}  ({reasons}){swap_text}")
        print()
    print("Always confirm with the kitchen - cross-contact is not captured here.")

if __name__ == "__main__":
    main()
