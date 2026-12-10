import csv
from configparser import ConfigParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "test_data"
DEMO_ORIGIN = "https://automationexercise.com"


def configuration():
    config = ConfigParser(interpolation=None)
    with (DATA / "config.ini").open(encoding="utf-8") as source:
        config.read_file(source)
    if config["site"]["base_url"].rstrip("/") != DEMO_ORIGIN:
        raise ValueError(f"This suite requires {DEMO_ORIGIN}")
    return config


def rows(filename):
    with (DATA / filename).open(newline="", encoding="utf-8-sig") as source:
        records = list(csv.DictReader(source))
    if not records or any(None in row or None in row.values() for row in records):
        raise ValueError(f"Missing or malformed test data in {filename}")
    return records


PRODUCTS = rows("testdata.csv")
PRODUCT = PRODUCTS[0]
LOGIN = rows("login.csv")[0]
REGISTRATION = rows("registration.csv")[0]
