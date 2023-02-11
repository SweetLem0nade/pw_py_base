import allure
from playwright.sync_api import Page

from components.modals.search_modal import SearchModal
from help.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.link import Link


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.search_modal = SearchModal(page)
        self.api_link = Link(page, locator="//a[text()='API']", name='API')
        self.docs_link = Link(page, locator="//a[text()='Docs']", name='Docs')
        self.search_button = Button(page, locator="button.DocSearch-Button", name='Search')

    def visit_docs(self):
        self.docs_link.click()

    def visit_api(self):
        self.api_link.click()

    def open_search(self):
        self.search_button.should_be_visible()
        self.search_button.hover()
        self.search_button.click()
        self.search_modal.modal_is_opened()

    @with_logging
    @allure.step('Выход с секции через сайдбар хедера')
    def logout_by_button(self):
        self.page.locator("//a/following-sibling::a[contains(@class,'logout')]").click()
        self.page.locator("//span[text()='Выйти']").click()
        self.page.get_by_text('Будет осуществлен выход из системы. Вы подтверждаете действие?').wait_for()
        self.page.get_by_role('button', name='Да').click()
        self.page.get_by_role('button', name='Войти').wait_for()
        return self

