from urllib.parse import urlsplit

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class Browser:
    def __init__(self, driver, base_url, timeout):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path="/"):
        self.driver.get(self.base_url + path)

    def path(self, expected):
        self.wait.until(
            lambda driver: urlsplit(driver.current_url).path == expected,
            message=f"Expected URL path {expected}",
        )

    def visible(self, css):
        return self.wait.until(
            ec.visibility_of_element_located((By.CSS_SELECTOR, css)),
            message=f"Expected visible element {css}",
        )

    def text(self, css):
        return self.visible(css).text.strip()

    def click(self, css):
        def click_when_ready(driver):
            try:
                element = ec.element_to_be_clickable((By.CSS_SELECTOR, css))(driver)
                if not element:
                    return False
                driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )
                element.click()
                return True
            except (ElementClickInterceptedException, StaleElementReferenceException):
                return False

        self.wait.until(click_when_ready, message=f"Could not click {css}")

    def fill(self, css, value):
        element = self.visible(css)
        element.clear()
        element.send_keys(value)

    def nav(self, path):
        self.click(f'.shop-menu a[href="{path}"]')
        self.path(path)
