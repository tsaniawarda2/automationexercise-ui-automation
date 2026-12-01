import pytest
import time

from constants.urls import *
from data.login_data import LOGIN_DATA
from data.register_data import REGISTER_DATA


@pytest.fixture(autouse=True)
def setup(login_page):
    login_page.goto()
    login_page.verify_on_login_page()


@pytest.fixture
def logged_in_user(page, login_page):
    # Get test data
    data = LOGIN_DATA["valid_login"]

    login_page.login(data["email"], data["password"])
    login_page.verify_login_success()

    return page

@pytest.fixture
def registered_user(register_page):
    # Get test data
    data = REGISTER_DATA["valid_register"]
    unique_email = f"qa_{int(time.time())}@example.com"

    register_page.register(data["name"], unique_email)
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

    yield {
        "name": data["name"],
        "email": unique_email,
        "password": data["password"],
    }
