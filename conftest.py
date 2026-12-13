import pytest

from data import (
    BUN_NAME,
    BUN_PRICE,
    FILLING2_NAME,
    FILLING2_PRICE,
    FILLING_NAME,
    FILLING_PRICE,
    FILLING_TYPE,
    SAUCE_NAME,
    SAUCE_PRICE,
    SAUCE_TYPE,
)
from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.database import Database
from praktikum.ingredient import Ingredient


@pytest.fixture
def database():
    return Database()


@pytest.fixture
def bun():
    return Bun(BUN_NAME, BUN_PRICE)


@pytest.fixture
def sauce():
    return Ingredient(SAUCE_TYPE, SAUCE_NAME, SAUCE_PRICE)


@pytest.fixture
def filling():
    return Ingredient(FILLING_TYPE, FILLING_NAME, FILLING_PRICE)


@pytest.fixture
def filling2():
    return Ingredient(FILLING_TYPE, FILLING2_NAME, FILLING2_PRICE)


@pytest.fixture
def burger(sauce, filling, filling2):
    # бургер из трёх ингредиентов: соус, начинка, начинка 2
    burger = Burger()
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)
    burger.add_ingredient(filling2)
    return burger
