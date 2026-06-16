from lib.coffee_shop import CoffeeShop
from lib.barista import Barista

def test_coffee_shop_instantiates():
    coffee_shop = CoffeeShop()

    assert coffee_shop.baristas == []

def test_coffee_shop_can_add_barista():
    barista = Barista("Marie", 80)
    coffee_shop = CoffeeShop()

    coffee_shop.add_barista(barista)

    assert coffee_shop.baristas == [barista]
    assert coffee_shop.baristas[0].name == "Marie"
    assert coffee_shop.baristas[0].skill_level == 80

def test_coffee_shop_can_serve_customer():
    barista = Barista("Marie", 80)
    coffee_shop = CoffeeShop()
    coffee_shop.add_barista(barista)

    assert coffee_shop.serve_customer("Americano") == "Here-s your amazing Americano!"