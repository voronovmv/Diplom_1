from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import (
    INGREDIENT_TYPE_SAUCE,
    INGREDIENT_TYPE_FILLING,
)


class TestDatabase:

    def test_database_initialization_creates_buns_and_ingredients(self):
        database = Database()

        assert len(database.buns) == 3
        assert len(database.ingredients) == 6

    def test_available_buns_returns_list_of_buns(self):
        database = Database()

        buns = database.available_buns()

        assert isinstance(buns, list)
        assert all(isinstance(bun, Bun) for bun in buns)

    def test_available_ingredients_returns_list_of_ingredients(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert isinstance(ingredients, list)
        assert all(isinstance(ingredient, Ingredient) for ingredient in ingredients)

    def test_available_buns_returns_correct_buns_data(self):
        database = Database()

        buns = database.available_buns()

        assert buns[0].get_name() == "black bun"
        assert buns[0].get_price() == 100

        assert buns[1].get_name() == "white bun"
        assert buns[1].get_price() == 200

        assert buns[2].get_name() == "red bun"
        assert buns[2].get_price() == 300

    def test_available_ingredients_returns_correct_ingredients_data(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert ingredients[0].get_type() == INGREDIENT_TYPE_SAUCE
        assert ingredients[0].get_name() == "hot sauce"
        assert ingredients[0].get_price() == 100

        assert ingredients[1].get_type() == INGREDIENT_TYPE_SAUCE
        assert ingredients[1].get_name() == "sour cream"
        assert ingredients[1].get_price() == 200

        assert ingredients[2].get_type() == INGREDIENT_TYPE_SAUCE
        assert ingredients[2].get_name() == "chili sauce"
        assert ingredients[2].get_price() == 300

        assert ingredients[3].get_type() == INGREDIENT_TYPE_FILLING
        assert ingredients[3].get_name() == "cutlet"
        assert ingredients[3].get_price() == 100

        assert ingredients[4].get_type() == INGREDIENT_TYPE_FILLING
        assert ingredients[4].get_name() == "dinosaur"
        assert ingredients[4].get_price() == 200

        assert ingredients[5].get_type() == INGREDIENT_TYPE_FILLING
        assert ingredients[5].get_name() == "sausage"
        assert ingredients[5].get_price() == 300