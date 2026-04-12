import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (
    INGREDIENT_TYPE_SAUCE,
    INGREDIENT_TYPE_FILLING
)


class TestIngredient:

    def test_ingredient_initialization(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)

        assert ingredient.type == INGREDIENT_TYPE_SAUCE
        assert ingredient.name == "hot sauce"
        assert ingredient.price == 100

    def test_get_price_returns_correct_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)

        assert ingredient.get_price() == 200

    def test_get_name_returns_correct_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "chili sauce", 150)

        assert ingredient.get_name() == "chili sauce"

    def test_get_type_returns_correct_type(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, "dinosaur", 300)

        assert ingredient.get_type() == INGREDIENT_TYPE_FILLING

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", 150),
        (INGREDIENT_TYPE_FILLING, "cutlet", 200),
        (INGREDIENT_TYPE_FILLING, "sausage", 300),
    ])
    def test_ingredient_with_different_values(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)

        assert ingredient.get_type() == ingredient_type
        assert ingredient.get_name() == name
        assert ingredient.get_price() == price