import logging
import re
from base64 import b64decode
from uuid import uuid4

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from utils.browser import Browser
from utils.data import ROOT, configuration
from utils.shop import continue_registration, login, register, synthetic_account

LOG = logging.getLogger(__name__)


def pytest_html_report_title(report):
    report.title = "E-Commerce Website Automation Testing Report"


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


@pytest.fixture(scope="session")
def settings():
    return configuration()


@pytest.fixture
def browser(request, settings, monkeypatch):
    options = webdriver.ChromeOptions()
    # Wait for catalog images to load before locating links in the product grid.
    options.page_load_strategy = "normal"
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    options.add_experimental_option(
        "prefs", {"credentials_enable_service": False, "profile.password_manager_enabled": False}
    )
    if request.config.getoption("--headless") or settings.getboolean("browser", "headless"):
        options.add_argument("--headless")
    monkeypatch.setenv("SE_CACHE_PATH", str(ROOT / ".selenium"))
    driver = webdriver.Chrome(options=options)
    request.addfinalizer(driver.quit)
    request.node.ui_driver = driver
    driver.set_page_load_timeout(settings.getint("browser", "page_load_seconds"))
    # The demo's AdSense loader can inject interstitials and alter catalog text.
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd(
        "Network.setBlockedURLs",
        {"urls": ["https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js*"]},
    )
    return Browser(
        driver, settings["site"]["base_url"], settings.getfloat("browser", "wait_seconds")
    )


@pytest.fixture
def registration(browser, request):
    account = synthetic_account()

    def cleanup():
        try:
            browser.open("/")
            if not browser.driver.find_elements("css selector", '.shop-menu a[href="/delete_account"]'):
                login(browser, account["email"], account["password"])
                if browser.driver.find_elements(
                    "css selector", ".login-form form p"
                ):
                    return  # Creation failed before the account was committed.
            browser.nav("/delete_account")
            assert browser.text('[data-qa="account-deleted"]').upper() == "ACCOUNT DELETED!"
        except (WebDriverException, AssertionError):
            request.node.cleanup_image = screenshot(browser.driver)
            raise

    def create():
        register(browser, account, lambda: request.addfinalizer(cleanup))
        return account

    return create


@pytest.fixture
def account(browser, registration):
    profile = registration()
    continue_registration(browser)
    return profile


def screenshot(driver):
    try:
        return driver.get_screenshot_as_base64()
    except WebDriverException as exc:
        LOG.warning("Could not capture screenshot: %s", exc)
        return None


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.failed:
        driver = getattr(item, "ui_driver", None)
        image = getattr(item, "cleanup_image", None)
        if not image and driver and report.when != "teardown":
            image = screenshot(driver)
        if image:
            directory = ROOT / "reports" / "screenshots"
            name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.nodeid)[:100]
            path = directory / f"{name}-{report.when}-{uuid4().hex[:8]}.png"
            try:
                directory.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b64decode(image))
                report.sections.append(("Failure screenshot", str(path)))
            except OSError as exc:
                LOG.warning("Could not write screenshot: %s", exc)
            report.extras = [*getattr(report, "extras", []), extras.png(image)]
    return report
