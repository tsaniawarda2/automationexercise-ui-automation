from playwright.sync_api import expect
from constants.urls import *


class ProductPage:
    def __init__(self, page):
        self.page = page

        # Locator
        self.link_product = page.get_by_role("link", name=" Products", exact=True)
        self.page_heading = page.get_by_role("heading", name="All Products", exact=True)
        self.search_field = page.get_by_placeholder("Search Product", exact=True)
        self.btn_search = page.locator("#submit_search")
        self.searched_heading = page.get_by_role(
            "heading", name="Searched Products", exact=True
        )
        self.product_info = page.locator(".productinfo p")

    def goto(self):
        self.page.goto(BASE_URL)
        self.link_product.click()

    def verify_on_product_page(self):
        expect(self.page).to_have_url(PRODUCT_URL)
        expect(self.page_heading).to_be_visible()

    def search_product(
        self,
        keyword,
    ):
        self.search_field.fill(keyword)
        self.btn_search.click()

    def verify_search_product(self, keyword, expected_result=True):
        expect(self.searched_heading).to_be_visible()

        product = self.product_info.filter(has_text=keyword)

        if expected_result:
            expect(product.first).to_be_visible()
        else:
            expect(product).to_have_count(0)
