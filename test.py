import pytest
from delivery_calculator import RegularDelivery, ExpressDelivery, FreeDelivery, Order

def test_regular_delivery_calculation():
    strategy = RegularDelivery()
    # При заказе 1000 руб: 300 + 1000*0.05 = 350
    assert strategy.calculate(1000) == 350.0

def test_express_delivery_calculation():
    strategy = ExpressDelivery()
    # При заказе 1000 руб: 500 + 1000*0.10 = 600
    assert strategy.calculate(1000) == 600.0

def test_free_delivery_over_5000():
    strategy = FreeDelivery()
    # При заказе 5000 руб - бесплатно
    assert strategy.calculate(5000) == 0.0
    assert strategy.calculate(10000) == 0.0

def test_free_delivery_under_5000():
    strategy = FreeDelivery()
    # При заказе 3000 руб - обычная доставка: 300 + 3000*0.05 = 450
    assert strategy.calculate(3000) == 450.0

def test_order_total_calculation():
    order = Order(2000, RegularDelivery())
    # Доставка: 300 + 2000*0.05 = 400, итого: 2000 + 400 = 2400
    assert order.get_total() == 2400.0

def test_change_strategy():
    order = Order(1000, RegularDelivery())
    assert order.get_total() == 1000 + 350  # 1350
    
    order.change_strategy(ExpressDelivery())
    assert order.get_total() == 1000 + 600  # 1600

def test_fail_demo():
    assert 1 == 2  # этот тест упадёт