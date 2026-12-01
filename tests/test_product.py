import pytest
from playwright.sync_api import expect

from data.product_data import *


@pytest.fixture(autouse=True)
def setup(product_page):
    product_page.goto()
    product_page.verify_on_product_page()


def test_search_with_valid_keyword(product_page):
    keyword = SEARCH_DATA["valid_keyword"]

    product_page.search_product(keyword)
    product_page.verify_search_product(keyword)


def test_search_with_invalid_keyword(product_page):
    keyword = SEARCH_DATA["invalid_keyword"]

    product_page.search_product(keyword)
    product_page.verify_search_product(keyword, expected_result=False)
