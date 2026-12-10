from utils.data import PRODUCT
from utils.shop import add_product, assert_line_item


def test_add_to_cart(browser):
    add_product(browser, PRODUCT)
    assert_line_item(browser, PRODUCT)
