from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from tests.data import (
    BURGER_PRICE_CASES,
    EXPECTED_RECEIPT,
    INGREDIENT_COUNT,
    MOVE_INGREDIENT_CASES,
    RECEIPT_BUN,
    RECEIPT_INGREDIENTS,
    REMOVE_INGREDIENT_INDEXES,
)


class TestBurger:
    def test_initial_state(self):
        burger = Burger()

        assert (burger.bun, burger.ingredients) == (None, [])

    def test_set_buns(self):
        burger = Burger()
        bun = Mock(spec=Bun)
        burger.set_buns(bun)

        assert burger.bun is bun

    def test_add_ingredient(self):
        burger = Burger()
        ingredient = Mock(spec=Ingredient)
        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    @pytest.mark.parametrize("index", REMOVE_INGREDIENT_INDEXES)
    def test_remove_ingredient(self, index):
        burger = Burger()
        ingredients = [Mock(spec=Ingredient) for _ in range(INGREDIENT_COUNT)]
        burger.ingredients = ingredients.copy()
        burger.remove_ingredient(index)

        assert burger.ingredients == ingredients[:index] + ingredients[index + 1:]

    @pytest.mark.parametrize("index, new_index, expected_order", MOVE_INGREDIENT_CASES)
    def test_move_ingredient(self, index, new_index, expected_order):
        burger = Burger()
        ingredients = [Mock(spec=Ingredient) for _ in range(INGREDIENT_COUNT)]
        burger.ingredients = ingredients.copy()
        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [ingredients[i] for i in expected_order]

    @pytest.mark.parametrize("bun_price, ingredient_prices, expected_price", BURGER_PRICE_CASES)
    def test_get_price(self, bun_price, ingredient_prices, expected_price):
        burger = Burger()
        burger.bun = Mock(spec=Bun)
        burger.bun.get_price.return_value = bun_price
        for price in ingredient_prices:
            ingredient = Mock(spec=Ingredient)
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt(self):
        burger = Burger()
        burger.bun = Mock(spec=Bun)
        burger.bun.get_name.return_value, burger.bun.get_price.return_value = RECEIPT_BUN
        for ingredient_type, name, price in RECEIPT_INGREDIENTS:
            ingredient = Mock(spec=Ingredient)
            ingredient.get_type.return_value = ingredient_type
            ingredient.get_name.return_value = name
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_receipt() == EXPECTED_RECEIPT
