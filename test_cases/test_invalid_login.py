from utils.data import LOGIN
from utils.shop import login, synthetic_account


def test_invalid_login(browser):
    credentials = synthetic_account()
    login(browser, credentials["email"], credentials["password"])
    browser.path("/login")
    assert browser.text(".login-form form p") == LOGIN["invalid_error"]
    assert not browser.driver.find_elements("css selector", '.shop-menu a[href="/logout"]')
