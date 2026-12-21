from data import (
    BUN_ONLY_PRICE,
    FILLING_NAME,
    FILLING_TYPE,
    PRICE_CASES,
    RECEIPT_EXPECTED,
    RECEIPT_MOCK_BUN_NAME,
    RECEIPT_MOCK_BUN_PRICE,
    RECEIPT_MOCK_FILLING_PRICE,
    RECEIPT_REAL,
    REAL_PRICE,
    SAUCE_NAME,
    SAUCE_PRICE,
    SAUCE_TYPE,
)
from unittest.mock import Mock

import pytest

from praktikum.burger import Burger


# Методов в TestBurger много, потому что Burger — единственный класс программы
# с логикой, и тесты разбиты по типам проверок (1 тест = 1 сценарий):
# - изменение состояния: set_buns, add_ingredient, remove_ingredient
#   (начало/середина/конец), move_ingredient (вперёд/назад/на своё место);
# - расчёт цены: формула на моках (параметризация), на реальных объектах,
#   бургер только из булок;
# - формат чека: на моках и на реальных объектах;
# - границы: пустой бургер, несуществующий индекс.
# Каждый тест содержит единственный assert и падает только по своему сценарию,
# поэтому при падении сразу видно, какая именно операция сломалась.
class TestBurger:
    def test_set_buns(self, bun):
        # создали бургер и назначили ему булку
        burger = Burger()
        burger.set_buns(bun)
        # проверяем, что булка назначена
        assert burger.bun == bun

    def test_add_ingredient(self, sauce):
        # создали бургер и добавили ингредиент
        burger = Burger()
        burger.add_ingredient(sauce)
        # проверяем, что ингредиент в списке
        assert burger.ingredients == [sauce]

    def test_remove_first(self, burger, filling, filling2):
        # удалили первый ингредиент
        burger.remove_ingredient(0)
        # проверяем порядок оставшихся
        assert burger.ingredients == [filling, filling2]

    def test_remove_middle(self, burger, sauce, filling2):
        # удалили средний ингредиент
        burger.remove_ingredient(1)
        # проверяем порядок оставшихся
        assert burger.ingredients == [sauce, filling2]

    def test_remove_last(self, burger, sauce, filling):
        # удалили последний ингредиент
        burger.remove_ingredient(2)
        # проверяем порядок оставшихся
        assert burger.ingredients == [sauce, filling]

    def test_move_forward(self, burger, filling, filling2, sauce):
        # переставили первый ингредиент в конец
        burger.move_ingredient(0, 2)
        # проверяем новый порядок
        assert burger.ingredients == [filling, filling2, sauce]

    def test_move_backward(self, burger, filling2, sauce, filling):
        # переставили последний ингредиент в начало
        burger.move_ingredient(2, 0)
        # проверяем новый порядок
        assert burger.ingredients == [filling2, sauce, filling]

    def test_move_same(self, burger, sauce, filling, filling2):
        # переставили ингредиент на своё место
        burger.move_ingredient(1, 1)
        # проверяем, что порядок не изменился
        assert burger.ingredients == [sauce, filling, filling2]

    # тест с моками: цены берутся из параметризации
    @pytest.mark.parametrize('bun_price, sauce_price, filling_price, expected_price', PRICE_CASES)
    def test_get_price_with_mocks(self, bun_price, sauce_price, filling_price, expected_price):
        # создали мок-объекты булки и ингредиентов
        mock_bun = Mock()
        mock_sauce = Mock()
        mock_filling = Mock()
        # указали возвращаемые значения для методов моков
        mock_bun.get_price.return_value = bun_price
        mock_sauce.get_price.return_value = sauce_price
        mock_filling.get_price.return_value = filling_price
        # собрали бургер из мок-объектов
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        # проверяем цену бургера: булка учитывается в двойном количестве
        assert burger.get_price() == expected_price

    def test_get_receipt_with_mocks(self):
        # создали мок-объекты булки и ингредиентов
        mock_bun = Mock()
        mock_sauce = Mock()
        mock_filling = Mock()
        # указали возвращаемые значения для методов моков
        mock_bun.get_name.return_value = RECEIPT_MOCK_BUN_NAME
        mock_bun.get_price.return_value = RECEIPT_MOCK_BUN_PRICE
        mock_sauce.get_type.return_value = SAUCE_TYPE
        mock_sauce.get_name.return_value = SAUCE_NAME
        mock_sauce.get_price.return_value = SAUCE_PRICE
        mock_filling.get_type.return_value = FILLING_TYPE
        mock_filling.get_name.return_value = FILLING_NAME
        mock_filling.get_price.return_value = RECEIPT_MOCK_FILLING_PRICE
        # собрали бургер из мок-объектов
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        # проверяем чек бургера целиком
        assert burger.get_receipt() == RECEIPT_EXPECTED

    def test_get_price_without_buns(self):
        # бургер без булок: цена не считается, а падает
        burger = Burger()
        # ловим исключение и проверяем его текст
        with pytest.raises(AttributeError) as exc_info:
            burger.get_price()
        assert 'get_price' in str(exc_info.value)

    def test_remove_ingredient_out_of_range(self, burger):
        # индекс за пределами списка ингредиентов
        # ловим исключение и проверяем его текст
        with pytest.raises(IndexError) as exc_info:
            burger.remove_ingredient(5)
        assert 'index' in str(exc_info.value)

    def test_get_price_real(self, bun, sauce, filling):
        # реальные булка и ингредиенты вместо моков
        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)
        # проверяем цену: булка учитывается в двойном количестве
        assert burger.get_price() == REAL_PRICE

    def test_get_price_bun_only(self, bun):
        # бургер только из булок, без начинок
        burger = Burger()
        burger.set_buns(bun)
        # проверяем цену двух булок
        assert burger.get_price() == BUN_ONLY_PRICE

    def test_get_receipt_real(self, bun, sauce, filling):
        # собрали бургер из реальных объектов
        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)
        # проверяем чек бургера целиком
        assert burger.get_receipt() == RECEIPT_REAL
