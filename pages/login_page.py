from playwright.sync_api import expect
from constants.urls import *


class LoginPage:
    def __init__(self, page):
        self.page = page

        # Locators
        self.link_login = page.get_by_role("link", name="Signup / Login")
        self.link_logout = page.get_by_role("link", name="Logout")
        self.link_delete_account = page.get_by_role("link", name="Delete Account")
        self.page_heading = page.get_by_role("heading", name="Login to your account")
        self.success_delete_heading = page.get_by_text("Account Deleted!")
        self.email_field = page.locator('[data-qa="login-email"]')
        self.password_field = page.locator('[data-qa="login-password"]')
        self.btn_login = page.get_by_role("button", name="Login")
        self.btn_continue = page.get_by_role("link", name="Continue")

        self.logged_in_info = page.locator("li", has_text="Logged in as")
        self.error_message = page.get_by_text("Your email or password is incorrect!")

    def goto(self):
        self.page.goto(BASE_URL)
        self.link_login.click()

    def verify_on_login_page(self):
        expect(self.page).to_have_url(LOGIN_URL)
        expect(self.page_heading).to_be_visible()

    def login(self, email, password):
        self.email_field.fill(email)
        self.password_field.fill(password)
        self.btn_login.click()

    def verify_login_success(self):
        expect(self.link_logout).to_be_visible()
        expect(self.link_delete_account).to_be_visible()
        expect(self.logged_in_info).to_be_visible()
        # expect(logged_in_info).to_have_text(f"Logged in as {username}")

    def verify_login_failed(self):
        expect(self.error_message).to_be_visible()

    def logout(self):
        expect(self.link_logout).to_be_visible()
        self.link_logout.click()

    def verify_logout_success(self):
        expect(self.page).to_have_url(LOGIN_URL)
        expect(self.page_heading).to_be_visible()

    def delete_account(self):
        expect(self.link_delete_account).to_be_visible()
        self.link_delete_account.click()

    def verify_delete_account_success(self):
        expect(self.page).to_have_url(DELETED_ACC_SUCCESS_URL)

        expect(self.success_delete_heading).to_be_visible()
        expect(self.btn_continue).to_be_visible()
        self.btn_continue.click()