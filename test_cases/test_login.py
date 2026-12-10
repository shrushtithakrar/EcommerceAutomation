from utils.shop import assert_logged_in, login


def test_valid_login(browser, account):
    browser.click('.shop-menu a[href="/logout"]')
    browser.path("/login")
    assert browser.text(".login-form h2") == "Login to your account"
    login(browser, account["email"], account["password"])
    browser.path("/")
    assert_logged_in(browser, account)
    assert browser.visible('.shop-menu a[href="/logout"]').is_displayed()
