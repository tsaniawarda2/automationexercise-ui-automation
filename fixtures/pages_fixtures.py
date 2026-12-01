import pytest

from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


@pytest.fixture
def register_page(page):
    return RegisterPage(page)


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def product_page(page):
    return ProductPage(page)
