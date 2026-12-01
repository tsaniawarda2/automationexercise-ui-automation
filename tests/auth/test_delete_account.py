import pytest

from data.login_data import *


@pytest.fixture(autouse=True)
def setup(login_page):
    login_page.goto()
    login_page.verify_on_login_page()


def test_delete_account_success(registered_user, login_page):
    login_page.delete_account()
    login_page.verify_delete_account_success()
