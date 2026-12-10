from utils.shop import assert_logged_in, continue_registration


def test_registration(browser, registration):
    profile = registration()
    browser.path("/account_created")
    continue_registration(browser)
    assert_logged_in(browser, profile)
