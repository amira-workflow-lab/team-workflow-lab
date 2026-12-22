import pytest

from cart.calculator import apply_discount, order_total, shipping_cost


def test_apply_discount_takes_off_percentage():
    assert apply_discount(200.0,10) == 180.0

def test_apply_discount_rejects_invalid_percent():
    with pytest.raises(ValueError):
        apply_discount(100.0,150)

def test_order_total_adds_price_times_quantity():
    items =[{"price": 10.0, "quantity":2}, {"price": 5.5, "quantity":1}]
    assert order_total(items) ==25.5

def test_order_total_of_empty_cart_is_zero():
    assert order_total([]) ==0.0

def test_order_total_rejects_zero_quantity():
    with pytest.raises(ValueError):
        order_total([{"price": 10.0, "quantity": 0}])

def test_shipping_is_free_from_50():
    assert shipping_cost(50.0) == 0.0
    assert shipping_cost(80.0) == 0.0

def test_shipping_fee_below_from_50():
    assert shipping_cost(49.99) == 4.99