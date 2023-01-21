import logging

import allure
from playwright.sync_api import Browser
from playwright.sync_api import Route, Request, ConsoleMessage, Dialog

from pages.procedure.notice_base import Notice
from .demo_pages import DemoPages
from .testcases import TestCases
from .tree.tree_list import TreeList


class App:
    def __init__(self, browser: Browser, base_url: str, **kwargs):

        self.browser = browser
        self.context = self.browser.new_context(**kwargs)
        self.page = self.context.new_page()
        self.base_url = base_url
        self.test_cases = TestCases(self.page)
        self.demo_pages = DemoPages(self.page)
        self.tree_list = TreeList(self.page)
        self.notice_base = Notice(self.page)

        def console_handler(message: ConsoleMessage):
            if message.type == 'error':
                logging.error(f'page:{self.page.url}, console error: {message.text}')

        def dialog_handler(dialog: Dialog):
            logging.warning(f'page:{self.page.url}, dialog error: {dialog.message}')
            dialog.accept()

        self.page.on('console', console_handler)
        self.page.on('dialog', dialog_handler)

        # Start tracing before creating / navigating a page.
        self.context.tracing.start(screenshots=True, snapshots=True, sources=True)

    @allure.step("Переход на секцию")
    def goto(self, endpoint: str, use_base_url=True):
        if use_base_url:
            self.page.goto(self.base_url + endpoint)
        else:
            self.page.goto(endpoint)

    @allure.step
    def navigate_to(self, menu: str):
        self.page.get_by_text(menu).click()
        self.page.wait_for_load_state()

    @allure.step("Авторизация через логин/пароль: " + "{login}/" + "{password}")
    def login(self, login: str, password: str):
        self.page.wait_for_load_state()
        self.page.get_by_placeholder("Введите E-mail").fill(login)
        self.page.get_by_placeholder("Ваш пароль").fill(password)
        self.page.get_by_role("button", name="Войти").click()
        self.page.get_by_role("link", name="Список лотов").nth(0).wait_for()

    @allure.step("Выход с секции через ссылку")
    def logout_by_link(self):
        self.page.goto('https://platform223-develop-corp-corp.roseltorg.tech/#logout')

    @allure.step("Выход с секции через боковое меню")
    def logout_by_button(self):
        self.page.locator("//a/following-sibling::a[contains(@class,'logout')]").click()
        self.page.locator("//span[text()='Выйти']").click()
        self.page.get_by_text("Будет осуществлен выход из системы. Вы подтверждаете действие?").wait_for()
        self.page.get_by_role("button", name="Да").click()
        self.page.get_by_role("button", name="Войти").wait_for()

    @allure.step
    def create_test(self, test_name: str, test_description: str):
        self.page.locator("#id_name").fill("hello")
        self.page.fill("input[name='name']", test_name)
        self.page.fill("textarea[name='description']", test_description)
        self.page.click("input[type='submit']")

    @allure.step
    def click_menu_button(self):
        self.page.click("//a[@class='menuBtn']")

    @allure.step
    def is_menu_button_visible(self):
        return self.page.is_visible("//a[@class='menuBtn']")

    @allure.step
    def get_location(self):
        return self.page.text_content("//div[@class='position']")

    @allure.step
    def intercept_request(self, url: str, payload: str):
        def handler(route: Route, request: Request):
            route.fulfill(status=200, body=payload)

        self.page.route(url, handler)

    @allure.step
    def stop_intercept(self, url: str):
        self.page.unroute(url)

    @allure.step
    def refresh_dashboard(self):
        self.page.click('input')

    @allure.step
    def get_total_tests_stats(self):
        return self.page.text_content('.total >> span')

    @allure.step
    def close(self):
        # Stop tracing and export it into a zip archive.
        self.context.tracing.stop(path="../.reports/trace.zip")
        self.page.close()
        self.context.close()
