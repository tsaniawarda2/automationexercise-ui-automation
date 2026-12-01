import pytest

from data.login_data import *


@pytest.fixture(autouse=True)
def setup(login_page):
    login_page.goto()
    login_page.verify_on_login_page()


def test_logout_success(logged_in_user, login_page):
    login_page.logout()
    login_page.verify_on_login_page()

