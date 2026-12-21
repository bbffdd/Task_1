from data import SAUCE_NAME, SAUCE_PRICE, SAUCE_TYPE


class TestIngredient:
    def test_get_name(self, sauce):
        # проверяем название ингредиента
        assert sauce.get_name() == SAUCE_NAME

    def test_get_price(self, sauce):
        # проверяем цену ингредиента
        assert sauce.get_price() == SAUCE_PRICE

    def test_get_type(self, sauce):
        # проверяем тип ингредиента
        assert sauce.get_type() == SAUCE_TYPE
