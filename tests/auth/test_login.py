import pytest

from data.login_data import *


@pytest.fixture(autouse=True)
def setup(login_page):
    login_page.goto()
    login_page.verify_on_login_page()


def test_login_with_valid_data(login_page):
    # Get test data
    data = LOGIN_DATA["valid_login"]

    login_page.login(data["email"], data["password"])
    login_page.verify_login_success()


def test_login_with_invalid_email(login_page):
    # Get test data
    data = LOGIN_DATA["invalid_email"]

    login_page.login(data["email"], data["password"])
    login_page.verify_login_failed()


def test_login_with_incorrect_password(login_page):
    # Get test data
    data = LOGIN_DATA["incorrect_password"]

    login_page.login(data["email"], data["password"])
    login_page.verify_login_failed()
