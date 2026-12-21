from data import (
    BUN_NAME,
    BUN_PRICE,
    DATABASE_BUNS_COUNT,
    DATABASE_INGREDIENTS_COUNT,
    SAUCE_NAME,
    SAUCE_PRICE,
    SAUCE_TYPE,
)


class TestDatabase:
    def test_available_buns(self, database):
        # проверяем количество булок в базе
        assert len(database.available_buns()) == DATABASE_BUNS_COUNT

    def test_available_ingredients(self, database):
        # проверяем количество ингредиентов в базе
        assert len(database.available_ingredients()) == DATABASE_INGREDIENTS_COUNT

    def test_first_bun(self, database):
        # берём первую булку из базы
        bun = database.available_buns()[0]
        # проверяем название и цену первой булки
        assert bun.get_name() == BUN_NAME
        assert bun.get_price() == BUN_PRICE

    def test_first_ingredient(self, database):
        # берём первый ингредиент из базы
        ingredient = database.available_ingredients()[0]
        # проверяем тип, название и цену первого ингредиента
        assert ingredient.get_type() == SAUCE_TYPE
        assert ingredient.get_name() == SAUCE_NAME
        assert ingredient.get_price() == SAUCE_PRICE
