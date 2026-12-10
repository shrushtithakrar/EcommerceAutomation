from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from utils.data import PRODUCT
from utils.shop import add_product, assert_line_item


def test_remove_from_cart(browser):
    add_product(browser, PRODUCT)
    assert_line_item(browser, PRODUCT)
    row = f"#product-{PRODUCT['product_id']}"
    browser.click(f"{row} .cart_quantity_delete")
    browser.wait.until(ec.invisibility_of_element_located((By.CSS_SELECTOR, row)))
    assert "Cart is empty!" in browser.text("#empty_cart")
