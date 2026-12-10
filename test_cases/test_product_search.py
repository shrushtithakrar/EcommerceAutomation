import pytest
from selenium.webdriver.common.by import By

from utils.data import PRODUCTS


@pytest.mark.parametrize("product", PRODUCTS, ids=[row["search"] for row in PRODUCTS])
def test_product_search(browser, product):
    browser.open("/")
    browser.nav("/products")
    browser.fill("#search_product", product["search"])
    browser.click("#submit_search")
    browser.wait.until(
        lambda driver: driver.find_element(
            By.CSS_SELECTOR, ".features_items h2.title"
        ).text.upper() == "SEARCHED PRODUCTS",
        message="Expected the searched products heading",
    )
    names = [
        " ".join(element.text.split())
        for element in browser.driver.find_elements(
            By.CSS_SELECTOR, ".features_items .productinfo p"
        )
    ]
    assert product["name"] in names
    assert all(product["search"].casefold() in name.casefold() for name in names), names
