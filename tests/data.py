from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


BUNS = [("black bun", 100), ("white bun", 0), ("red bun", 12.5)]
INGREDIENTS = [
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 10),
    (INGREDIENT_TYPE_FILLING, "cutlet", 12.5),
]
INGREDIENT_COUNT = 3
REMOVE_INGREDIENT_INDEXES = [0, 1, 2]
MOVE_INGREDIENT_CASES = [
    (0, 2, [1, 2, 0]),
    (2, 0, [2, 0, 1]),
    (1, 1, [0, 1, 2]),
]
BURGER_PRICE_CASES = [
    (100, [], 200),
    (100, [10, 20], 230),
    (12.5, [0.5], 25.5),
]
RECEIPT_BUN = ("test bun", 100)
RECEIPT_INGREDIENTS = [
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 10),
    (INGREDIENT_TYPE_FILLING, "cutlet", 20),
]
EXPECTED_RECEIPT = (
    "(==== test bun ====)\n"
    "= sauce hot sauce =\n"
    "= filling cutlet =\n"
    "(==== test bun ====)\n\n"
    "Price: 230"
)
DATABASE_BUNS = [("black bun", 100), ("white bun", 200), ("red bun", 300)]
DATABASE_INGREDIENTS = [
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
    (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
    (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
    (INGREDIENT_TYPE_FILLING, "cutlet", 100),
    (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
    (INGREDIENT_TYPE_FILLING, "sausage", 300),
]
