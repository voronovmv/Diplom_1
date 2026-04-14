import pytest

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (
    INGREDIENT_TYPE_SAUCE,
    INGREDIENT_TYPE_FILLING,
)
from unittest.mock import Mock


class TestBurger:
    def test_set_buns_affects_burger_price(self):
        burger = Burger()
        bun = Bun("black bun", 100)

        burger.set_buns(bun)

        assert burger.get_price() == 200

    def test_add_ingredient_adds_ingredient_to_receipt(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)

        assert "sauce hot sauce" in burger.get_receipt()

    def test_remove_ingredient_removes_item_from_receipt(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)

        burger.set_buns(bun)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        burger.remove_ingredient(0)

        receipt = burger.get_receipt()

        assert "hot sauce" not in receipt
        assert "filling cutlet" in receipt

    def test_move_ingredient_changes_ingredients_order_in_receipt(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)
        ingredient_3 = Ingredient(INGREDIENT_TYPE_SAUCE, "chili sauce", 300)

        burger.set_buns(bun)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.move_ingredient(2, 0)

        receipt = burger.get_receipt()

        assert receipt.index("sauce chili sauce") < receipt.index("sauce hot sauce")
        assert receipt.index("sauce hot sauce") < receipt.index("filling cutlet")

    @pytest.mark.parametrize(
        "bun_price, ingredients, expected_price",
        [
            (100, [], 200),
            (100, [100], 300),
            (100, [100, 200], 500),
            (200, [100, 200, 300], 1000),
        ]
    )
    def test_get_price_returns_correct_price(self, bun_price, ingredients, expected_price):
        burger = Burger()
        bun = Bun("test bun", bun_price)
        burger.set_buns(bun)

        for index, ingredient_price in enumerate(ingredients):
            ingredient = Ingredient(
                INGREDIENT_TYPE_SAUCE,
                f"sauce_{index}",
                ingredient_price,
            )
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_receipt_returns_correct_receipt(self):
        burger = Burger()
        bun = Bun("black bun", 100)
        ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)

        burger.set_buns(bun)
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce hot sauce =\n"
            "= filling cutlet =\n"
            "(==== black bun ====)\n\n"
            "Price: 500"
        )

        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_with_mocks(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = "black bun"
        bun.get_price.return_value = 100

        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "hot sauce"
        ingredient.get_price.return_value = 100

        burger.set_buns(bun)
        burger.add_ingredient(ingredient)

        receipt = burger.get_receipt()

        assert "black bun" in receipt
        assert "sauce hot sauce" in receipt
        assert "Price: 300" in receipt
