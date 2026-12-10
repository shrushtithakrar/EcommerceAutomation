from selenium.webdriver.common.by import By

from utils.data import PRODUCT
from utils.shop import product_details, rupees


def test_product_details(browser):
    product_details(browser, PRODUCT)
    assert browser.text(".product-information h2") == PRODUCT["name"]
    assert rupees(browser.text(".product-information > span > span")) == int(PRODUCT["price"])
    details = browser.visible(".product-information").find_elements(By.TAG_NAME, "p")
    assert f"Category: {PRODUCT['category']}" in [element.text for element in details]
    assert f"Availability: {PRODUCT['availability']}" in [element.text for element in details]
