import allure
from playwright.sync_api import Page


class TestCases:
    def __init__(self, page: Page):
        self.page = page

    @allure.step
    def check_test_exists(self, test_name: str):
        return self.page.query_selector("//td[contains(text(),'" + test_name + "')]") is not None

    @allure.step
    def delete_test_by_name(self, test_name: str):
        self.page.query_selector(
            "//td[contains(text(),'" + test_name + "')]/..//button[contains(text(),'Delete')]").click()
        self.page.wait_for_timeout(300)

    @allure.step
    def check_columns_hidden(self):
        description = self.page.is_hidden("//th[@class='thDes']")
        author = self.page.is_hidden("//th[@class='thAuthor']")
        executor = self.page.is_hidden("//th[@class='thLast']")
        return description and author and executor
