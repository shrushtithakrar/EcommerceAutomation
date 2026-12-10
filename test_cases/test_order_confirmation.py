from urllib.parse import urlsplit

from utils.data import DEMO_ORIGIN, PRODUCT
from utils.shop import assert_line_item, checkout


def test_order_confirmation(browser, account):
    checkout(browser, PRODUCT)
    assert_line_item(browser, PRODUCT)
    browser.fill('textarea[name="message"]', "Synthetic order for UI testing")
    browser.click('a[href="/payment"]')
    browser.path("/payment")
    current = urlsplit(browser.driver.current_url)
    assert f"{current.scheme}://{current.netloc}" == DEMO_ORIGIN
    for field, value in {
        "name-on-card": account["name"],
        "card-number": "4242424242424242",
        "cvc": "123",
        "expiry-month": "12",
        "expiry-year": "2099",
    }.items():
        browser.fill(f'[data-qa="{field}"]', value)
    browser.click('[data-qa="pay-button"]')
    assert browser.text('[data-qa="order-placed"]').upper() == "ORDER PLACED!"
    assert browser.text('[data-qa="order-placed"] + p') == (
        "Congratulations! Your order has been confirmed!"
    )
