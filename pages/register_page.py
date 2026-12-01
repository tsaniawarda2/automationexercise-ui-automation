from playwright.sync_api import expect
from constants.urls import *


class RegisterPage:
    def __init__(self, page):
        self.page = page

        # Locators
        self.name_field = page.locator('[data-qa="signup-name"]')
        self.email_field = page.locator('[data-qa="signup-email"]')
        self.btn_register = page.get_by_role("button", name="Signup")

        self.page_heading = page.get_by_text("Enter Account Information")
        self.success_heading = page.get_by_text("Account Created!")
        self.input_name = page.locator("#name")
        self.input_email = page.locator("#email")
        self.input_password = page.locator("#password")
        self.input_first_name = page.locator("#first_name")
        self.input_last_name = page.locator("#last_name")
        self.input_address = page.locator("#address1")
        self.input_country = page.locator("#country")
        self.input_state = page.locator("#state")
        self.input_city = page.locator("#city")
        self.input_zipcode = page.locator("#zipcode")
        self.input_mobile_number = page.locator("#mobile_number")

        self.btn_create_account = page.get_by_role("button", name="Create Account")
        self.btn_continue = page.get_by_role("link", name="Continue")

        self.error_message = page.get_by_text("Email Address already exist!")

    def register(self, name, email):
        self.name_field.fill(name)
        self.email_field.fill(email)
        self.btn_register.click()

    def verify_on_register_page(self):
        expect(self.page).to_have_url(REGISTER_URL)
        expect(self.page_heading).to_be_visible()

    def input_account_info(
        self,
        password,
        first_name,
        last_name,
        address,
        country,
        state,
        city,
        zipcode,
        mobile_number,
    ):
        self.input_password.fill(password)
        self.input_first_name.fill(first_name)
        self.input_last_name.fill(last_name)
        self.input_address.fill(address)
        self.input_country.select_option(label=country)
        self.input_state.fill(state)
        self.input_city.fill(city)
        self.input_zipcode.fill(zipcode)
        self.input_mobile_number.fill(mobile_number)
        self.btn_create_account.click()

    def verify_register_success(self):
        expect(self.page).to_have_url(REGISTER_SUCCESS_URL)

        expect(self.success_heading).to_be_visible()
        expect(self.btn_continue).to_be_visible()
        self.btn_continue.click()

    def verify_register_failed(self):
        expect(self.error_message).to_be_visible()