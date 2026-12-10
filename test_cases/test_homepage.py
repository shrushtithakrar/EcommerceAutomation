def test_homepage(browser):
    browser.open("/")
    browser.path("/")
    assert browser.visible(".logo img").get_property("naturalWidth") > 0
    assert browser.text("#slider-carousel .item.active h1") == "AutomationExercise"
    assert browser.text(".features_items h2.title").upper() == "FEATURES ITEMS"
    for path in ("/products", "/view_cart", "/login", "/test_cases"):
        assert browser.visible(f'.shop-menu a[href="{path}"]').is_displayed()
    browser.nav("/test_cases")
    assert "Test Cases" in browser.driver.title
    browser.nav("/")
    assert browser.visible(".features_items").is_displayed()
