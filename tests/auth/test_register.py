import pytest

from data.register_data import *


@pytest.fixture(autouse=True)
def setup(login_page):
    login_page.goto()
    login_page.verify_on_login_page()


def test_register_with_valid_data(register_page, login_page):
    # Get test data
    data = REGISTER_DATA["valid_register"]

    register_page.register(data["name"], data["email"])
    register_page.verify_on_register_page()

    register_page.input_account_info(
        password=data["password"],
        first_name=data["first_name"],
        last_name=data["last_name"],
        address=data["address"],
        country=data["country"],
        state=data["state"],
        city=data["city"],
        zipcode=data["zipcode"],
        mobile_number=data["mobile_number"],
    )

    register_page.verify_register_success()

    # Cleanup
    login_page.delete_account()
    login_page.verify_delete_account_success()


def test_register_with_existing_email(register_page):
    # Get test data
    data = REGISTER_DATA["existing_email"]

    register_page.register(data["name"], data["email"])
    register_page.verify_register_failed()
