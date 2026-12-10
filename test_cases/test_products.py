from selenium.webdriver.common.by import By

from utils.data import PRODUCTS
from utils.shop import rupees


def test_product_display(browser):
    browser.open("/")
    browser.nav("/products")
    assert browser.text(".features_items h2.title").upper() == "ALL PRODUCTS"
    browser.visible(".features_items .productinfo")
    cards = browser.driver.find_elements(By.CSS_SELECTOR, ".features_items .productinfo")
    products = {}
    for card in cards:
        name = " ".join(card.find_element(By.TAG_NAME, "p").text.split())
        price = rupees(card.find_element(By.TAG_NAME, "h2").text)
        assert name and price > 0, f"Invalid product listing: {name!r}, {price}"
        products[name] = price
    for product in PRODUCTS:
        assert products.get(product["name"]) == int(product["price"])
