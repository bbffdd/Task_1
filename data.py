"""Тестовые данные юнит-тестов проекта Stellar Burgers."""

from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE

# Тестовая булка
BUN_NAME = 'black bun'
BUN_PRICE = 100

# Тестовые ингредиенты
SAUCE_TYPE = INGREDIENT_TYPE_SAUCE
SAUCE_NAME = 'hot sauce'
SAUCE_PRICE = 100

FILLING_TYPE = INGREDIENT_TYPE_FILLING
FILLING_NAME = 'cutlet'
FILLING_PRICE = 100

FILLING2_NAME = 'dinosaur'
FILLING2_PRICE = 200

# Данные для теста get_price с моками:
# bun_price, sauce_price, filling_price, expected_price
# булка в бургере всегда берётся в двойном количестве
PRICE_CASES = [
    (100, 100, 200, 500),
    (200, 50, 0, 450),
]

# Данные для теста get_receipt с моками
RECEIPT_MOCK_BUN_NAME = 'mock bun'
RECEIPT_MOCK_BUN_PRICE = 100
RECEIPT_MOCK_FILLING_PRICE = 200
RECEIPT_EXPECTED = (
    '(==== mock bun ====)\n'
    '= sauce hot sauce =\n'
    '= filling cutlet =\n'
    '(==== mock bun ====)\n'
    '\nPrice: 500'
)

# Составы базы данных
DATABASE_BUNS_COUNT = 3
DATABASE_INGREDIENTS_COUNT = 6

# Цены бургера из реальных объектов: булка 100 * 2 + соус 100 + начинка 100
REAL_PRICE = 400
# Цена бургера только из булок, без начинок: 100 * 2
BUN_ONLY_PRICE = 200
# Чек бургера из реальных объектов
RECEIPT_REAL = (
    '(==== black bun ====)\n'
    '= sauce hot sauce =\n'
    '= filling cutlet =\n'
    '(==== black bun ====)\n'
    '\nPrice: 400'
)
