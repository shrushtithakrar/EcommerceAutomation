from utils.data import PRODUCT
from utils.shop import assert_line_item, checkout, rupees


def test_checkout(browser, account):
    checkout(browser, PRODUCT)
    for address in ("#address_delivery", "#address_invoice"):
        lines = browser.text(address).splitlines()
        assert any(
            f"{account['first_name']} {account['last_name']}" in line for line in lines
        )
        for field in ("company", "address1", "address2", "country", "mobile_number"):
            assert account[field] in lines, f"{address} missing {field}"
        locality = f"{account['city']} {account['state']} {account['zipcode']}"
        assert locality in [" ".join(line.split()) for line in lines]
    total = assert_line_item(browser, PRODUCT)
    assert rupees(browser.text("#cart_info tbody tr:last-child .cart_total_price")) == total
    assert browser.visible('a[href="/payment"]').is_displayed()
