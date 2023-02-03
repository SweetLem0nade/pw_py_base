import logging

import allure
from playwright.sync_api import Browser
from playwright.sync_api import ConsoleMessage, Dialog

from help.loguru_decorator import with_logging
from pages.procedure.notice_base import Notice
from pages.tree.tree_list import TreeList
from settings import DEFAULT_TIMEOUT, TRACE_FILE_DIR, IS_DIALOG_HANDLER, IS_CONSOLE_HANDLER


class App:
    __yellow_color = '\33[33m'
    __reset_color = '\033[0m'

    def __init__(self, browser: Browser, base_url: str, **kwargs):
        self.browser = browser
        self.context = self.browser.new_context(**kwargs)
        self.context.set_default_timeout(DEFAULT_TIMEOUT)
        self.page = self.context.new_page()
        self.base_url = base_url

        self.tree_list = TreeList(self.page)
        self.notice_base = Notice(self.page)

        def console_handler(message: ConsoleMessage):
            if IS_CONSOLE_HANDLER and message.type == 'error':
                logging.error(
                    f'{self.__yellow_color}URL:{self.__reset_color} {self.page.url}, '
                    f'{self.__yellow_color}CONSOLE:{self.__reset_color} {message.text}')

        def dialog_handler(dialog: Dialog):
            if IS_DIALOG_HANDLER:
                logging.warning(
                    f'{self.__yellow_color}URL:{self.__reset_color} {self.page.url},'
                    f'{self.__yellow_color}dialog error:{self.__reset_color} {dialog.message}')
                dialog.accept()

        self.page.on('console', console_handler)
        self.page.on('dialog', dialog_handler)

    @with_logging
    @allure.step("Переход на секцию")
    def go_to_url(self, endpoint: str, use_base_url=True):
        if use_base_url:
            self.page.goto(self.base_url + endpoint)
        else:
            self.page.goto(endpoint)
        return self

    @with_logging
    @allure.step("Авторизация через логин/пароль: " + "{login}/" + "{password}")
    def auth_by_login_password(self, login: str, password: str):
        self.page.wait_for_load_state()
        self.page.get_by_placeholder("Введите E-mail").fill(login)
        self.page.get_by_placeholder("Ваш пароль").fill(password)
        self.page.get_by_role("button", name="Войти").click()
        self.page.get_by_role("link", name="Список лотов").nth(0).wait_for()
        return self

    @with_logging
    @allure.step("Выход с секции через ссылку")
    def logout_by_link(self):
        self.page.goto('https://platform223-develop-corp-corp.roseltorg.tech/#logout')
        return self

    @with_logging
    @allure.step("Выход с секции через боковое меню")
    def logout_by_button(self):
        self.page.locator("//a/following-sibling::a[contains(@class,'logout')]").click()
        self.page.locator("//span[text()='Выйти']").click()
        self.page.get_by_text("Будет осуществлен выход из системы. Вы подтверждаете действие?").wait_for()
        self.page.get_by_role("button", name="Да").click()
        self.page.get_by_role("button", name="Войти").wait_for()
        return self

    @with_logging
    @allure.step('Закрытие страницы и контекста')
    def close(self):
        try:
            self.context.tracing.stop(path=TRACE_FILE_DIR)
        except Exception:
            pass
        self.page.close()
        self.context.close()
