# E-Commerce Website Automation Testing Framework

This project exercises the main shopping flows on the public [Automation Exercise demo](https://automationexercise.com/). It verifies that a shopper can register, sign in, browse products, manage a cart, review checkout details, and complete a demo order. The suite also checks that the site rejects invalid login credentials. Scenario design follows the site's [official practice cases](https://automationexercise.com/test_cases).

## Technologies

| Technology | Role |
| --- | --- |
| Python 3.12 | Runtime and standard-library CSV and INI parsing |
| Selenium WebDriver | Browser automation, selectors, and explicit waits |
| Google Chrome and Selenium Manager | Visible browser and automatic ChromeDriver resolution |
| pytest | Discovery, fixtures, assertions, and data-driven execution |
| pytest-html | Self-contained HTML report with failure details and embedded screenshots |

## Project layout

```text
EcommerceAutomation/
├── .venv/                       Local Python environment
├── test_cases/
│   ├── test_login.py
│   ├── test_invalid_login.py
│   ├── test_registration.py
│   ├── test_homepage.py
│   ├── test_products.py
│   ├── test_product_search.py
│   ├── test_product_details.py
│   ├── test_add_to_cart.py
│   ├── test_remove_from_cart.py
│   ├── test_checkout.py
│   └── test_order_confirmation.py
├── test_data/
│   ├── config.ini
│   ├── config.properties
│   ├── login.csv
│   ├── registration.csv
│   └── testdata.csv
├── reports/
│   ├── screenshots/
│   └── test_report.html
├── utils/
│   ├── __init__.py
│   ├── browser.py
│   ├── data.py
│   └── shop.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── setup.bat
├── run_tests.bat
├── README.md
└── .gitignore
```

`.selenium/` is the local driver cache. The virtual environment, driver cache, and generated reports are ignored by Git. Earlier verification reports may also be present under `reports/`.

## Clone and run on Windows

Install Git for Windows, Python 3.12, and Google Chrome. For a private repository, accept the owner's GitHub invitation and sign in with the account that has access. Copy the HTTPS address under **Code** on GitHub. Replace `OWNER` below with the repository owner's GitHub username.

```powershell
git clone https://github.com/OWNER/EcommerceAutomation.git
Set-Location EcommerceAutomation
.\setup.bat
.\run_tests.bat
```

Open the cloned folder in VS Code if you want to view the source. `setup.bat` creates a local `.venv` and installs the tested package versions. `run_tests.bat` runs all tests in visible Chrome and opens the new self-contained report at `reports/test_report.html`. Check the terminal summary and the report if any test fails. The first run needs internet access for the demo site and Selenium Manager's driver download.

### Manual setup and activation

From the cloned folder, run these PowerShell commands if you prefer to set up the environment manually.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

If PowerShell blocks activation, run commands directly with `.\.venv\Scripts\python.exe`. Select that interpreter in VS Code using **Python: Select Interpreter**. Selenium Manager locates Chrome and resolves ChromeDriver on the first browser run.

## Test cases

| Scenario | Test module | What it verifies |
| --- | --- | --- |
| Valid login | `test_login.py` | A freshly created shopper can log out and sign back in with valid credentials. The account name appears in the navigation. |
| Invalid login | `test_invalid_login.py` | Unregistered synthetic credentials produce the expected error and leave the shopper signed out. |
| Registration | `test_registration.py` | Submitting the signup form creates a unique demo account and signs in the new shopper. |
| Homepage | `test_homepage.py` | The logo, hero, and featured products are visible, and the official test-case page is reachable through navigation. |
| Product display | `test_products.py` | The catalog shows named, priced products and matches the CSV reference prices. |
| Product search | `test_product_search.py` | Both CSV search terms return the expected product and relevant matches. |
| Product details | `test_product_details.py` | The detail page shows the expected product name, price, category, and availability. |
| Add to cart | `test_add_to_cart.py` | The cart shows the expected item, unit price, quantity, and line total. |
| Remove from cart | `test_remove_from_cart.py` | The selected item disappears and the empty-cart message appears. |
| Checkout | `test_checkout.py` | The delivery and billing addresses match the account data, and the order total matches the cart. |
| Order confirmation | `test_order_confirmation.py` | The demo payment form accepts synthetic card data and displays the order confirmation. |

## Framework architecture and test data

- `conftest.py` creates one Chrome session per test, closes it during fixture teardown, provisions unique accounts for tests that need them, and verifies deletion during cleanup. The failure hook saves a PNG and embeds it in the HTML report when a browser is available.
- `utils/browser.py` provides navigation, input, and explicit waits for elements. `utils/shop.py` contains reusable account, catalog, cart, and checkout steps. Scenario-specific assertions live in `test_cases/`.
- `utils/data.py` reads CSV files with `csv.DictReader` and loads `test_data/config.ini` with `ConfigParser`. The INI file controls the demo URL, headless mode, and timeouts. `config.properties` is a reference file.
- `login.csv` holds the synthetic email domain and expected invalid-login message. `registration.csv` provides a fictional shopper's name and address. `testdata.csv` contains search terms and expected catalog, detail, and cart values. Account fixtures generate a unique email and password in memory for each account.

## Run tests and generate the report

Run these commands from the project directory. Chrome opens visibly by default. Append `--headless` to run without a window.

```powershell
# Discover tests
.\.venv\Scripts\python.exe -m pytest --collect-only -q

# Run one module or a single test
.\.venv\Scripts\python.exe -m pytest -v test_cases/test_product_search.py
.\.venv\Scripts\python.exe -m pytest -v test_cases/test_login.py::test_valid_login

# Run every test
.\.venv\Scripts\python.exe -m pytest -v

# Generate and open the final report
.\.venv\Scripts\python.exe -m pytest -v --html=reports/test_report.html --self-contained-html
Invoke-Item .\reports\test_report.html
```

The final report uses the standard pytest-html layout with an execution summary, environment details, test names, durations, and failure logs. A failure screenshot is available when Chrome can capture the page. The plain full-suite command writes `reports/report.html` by default.

## Final execution results

Final visible Chrome run against the live demo on December 11, 2026.

| Collected | Passed | Failed | Skipped | Errors | Duration |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 12 | 0 | 0 | 0 | 221.14 s |

All 11 scenarios passed. Product search ran twice, once for each CSV input. The run used Python 3.12.0, Selenium 4.55.0, pytest 9.2.0, pytest-html 4.2.0, Chrome 158.0.8127.89, and ChromeDriver 158.0.8127.107.

During earlier runs, an ad interrupted the payment transition, extra text appeared in catalog names, and one product link click left the browser on the catalog. The affected tests passed individually after the relevant changes. The browser now blocks the demo's AdSense loader and waits for pages to finish loading before continuing. The final full run passed with the original assertions.

Open the [final HTML report](reports/test_report.html). Screenshots from earlier failures remain under `reports/screenshots/`.

## Limitations and future enhancements

- The suite relies on a public demo and a network connection. Site downtime, catalog changes, or missing driver downloads can affect execution.
- Chrome blocks the demo's third-party AdSense loader during these tests. A live ad intercepted the payment-page transition, and the catalog displayed extra text within product names even though the server HTML contained the expected names. Advertising behavior is outside this suite's coverage.
- Coverage targets desktop Chrome and the specified shopping flows. Additional browsers, mobile viewport coverage, and more catalog data are possible extensions.
- Account cleanup depends on the demo's account deletion feature and site availability. Payment uses synthetic card data on the demo website.
- A future CI job could run Chrome headlessly and retain HTML reports and screenshots as build artifacts.
