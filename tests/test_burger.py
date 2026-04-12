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

    def test_burger_initialization(self):
        burger = Burger()

        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_sets_bun(self):
        burger = Burger()
        bun = Bun("black bun", 100)

        burger.set_buns(bun)

        assert burger.bun == bun

    def test_add_ingredient_adds_ingredient_to_list(self):
        burger = Burger()
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)

        burger.add_ingredient(ingredient)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_remove_ingredient_removes_ingredient_by_index(self):
        burger = Burger()
        ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)

        burger.remove_ingredient(0)

        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient_2

    def test_move_ingredient_moves_ingredient_to_new_index(self):
        burger = Burger()
        ingredient_1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ingredient_2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)
        ingredient_3 = Ingredient(INGREDIENT_TYPE_SAUCE, "chili sauce", 300)

        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        burger.add_ingredient(ingredient_3)

        burger.move_ingredient(2, 0)

        assert burger.ingredients[0] == ingredient_3
        assert burger.ingredients[1] == ingredient_1
        assert burger.ingredients[2] == ingredient_2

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
                ingredient_price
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
        