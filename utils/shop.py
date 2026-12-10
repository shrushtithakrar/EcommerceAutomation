from secrets import token_hex
from uuid import uuid4

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from utils.data import LOGIN, REGISTRATION


def synthetic_account():
    return {
        **REGISTRATION,
        "email": f"ae-qa-{uuid4().hex}@{LOGIN['email_domain']}",
        "password": token_hex(16),
    }


def login(browser, email, password):
    browser.open("/login")
    browser.fill('[data-qa="login-email"]', email)
    browser.fill('[data-qa="login-password"]', password)
    browser.click('[data-qa="login-button"]')


def register(browser, account, before_submit):
    browser.open("/login")
    browser.fill('[data-qa="signup-name"]', account["name"])
    browser.fill('[data-qa="signup-email"]', account["email"])
    browser.click('[data-qa="signup-button"]')
    browser.path("/signup")
    browser.click("#id_gender1")
    for field in (
        "password", "first_name", "last_name", "company", "address1",
        "address2", "state", "city", "zipcode", "mobile_number",
    ):
        browser.fill(f"#{field}", account[field])
    for field, value in {"days": "10", "months": "5", "years": "1990"}.items():
        Select(browser.visible(f"#{field}")).select_by_value(value)
    Select(browser.visible("#country")).select_by_visible_text(account["country"])
    before_submit()
    browser.click('[data-qa="create-account"]')


def continue_registration(browser):
    assert browser.text('[data-qa="account-created"]').upper() == "ACCOUNT CREATED!"
    browser.click('[data-qa="continue-button"]')


def assert_logged_in(browser, account):
    assert browser.text(".shop-menu a:has(.fa-user)") == (
        f"Logged in as {account['name']}"
    )


def product_details(browser, product):
    browser.open("/")
    browser.nav("/products")
    path = f"/product_details/{product['product_id']}"
    browser.click(f'.features_items a[href="{path}"]')
    browser.path(path)


def add_product(browser, product):
    product_details(browser, product)
    browser.fill("#quantity", product["quantity"])
    browser.click(".product-information button.cart")
    assert browser.text("#cartModal .modal-title") == "Added!"
    browser.click('#cartModal a[href="/view_cart"]')
    browser.path("/view_cart")


def rupees(text):
    prefix, amount = text.split(maxsplit=1)
    assert prefix == "Rs.", f"Unexpected currency in {text!r}"
    return int(amount.replace(",", ""))


def assert_line_item(browser, product):
    row = browser.visible(f"#product-{product['product_id']}")
    assert row.find_element(By.CSS_SELECTOR, ".cart_description h4").text == product["name"]
    price = rupees(row.find_element(By.CSS_SELECTOR, ".cart_price").text)
    quantity = int(row.find_element(By.CSS_SELECTOR, ".cart_quantity").text)
    total = rupees(row.find_element(By.CSS_SELECTOR, ".cart_total").text)
    assert price == int(product["price"])
    assert quantity == int(product["quantity"])
    assert total == price * quantity
    return total


def checkout(browser, product):
    add_product(browser, product)
    browser.click(".check_out")
    browser.path("/checkout")
