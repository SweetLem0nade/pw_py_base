import logging

import allure
from playwright.sync_api import Browser
from playwright.sync_api import ConsoleMessage, Dialog
from requests import Response

from components.modals.create_notice_modal import CreateNoticeModal
from components.navigation.header.header import Header
from components.navigation.sidebar.sidebar import SideBar
from help.loguru_decorator import with_logging
from pages.notice.notice import Notice
from settings import DEFAULT_TIMEOUT, TRACE_FILE_DIR, IS_DIALOG_HANDLER, IS_CONSOLE_HANDLER


class BasePage:
    __yellow_color = '\33[33m'
    __reset_color = '\033[0m'

    def __init__(self, browser: Browser, base_url: str, **kwargs) -> None:
        self.browser = browser
        self.context = self.browser.new_context(**kwargs)
        self.context.set_default_timeout(DEFAULT_TIMEOUT)
        self.page = self.context.new_page()
        self.base_url = base_url

        self.sidebar = SideBar(self.page)
        self.notice = Notice(self.page)
        self.header = Header(self.page)
        self.create_notice_modal = CreateNoticeModal(self.page)

        def console_handler(message: ConsoleMessage) -> None:
            if IS_CONSOLE_HANDLER == 'True' and message.type == 'error':
                logging.error(
                    f'{self.__yellow_color}URL:{self.__reset_color} {self.page.url},'
                    f'{self.__yellow_color}CONSOLE:{self.__reset_color} {message.text}')

        def dialog_handler(dialog: Dialog) -> None:
            if IS_DIALOG_HANDLER == 'True':
                logging.warning(
                    f'{self.__yellow_color}URL:{self.__reset_color} {self.page.url},'
                    f'{self.__yellow_color}dialog error:{self.__reset_color} {dialog.message}')
                dialog.accept()

        self.page.on('console', console_handler)
        self.page.on('dialog', dialog_handler)

    @with_logging
    @allure.step('Переход на секцию')
    def go_to_url(self, endpoint: str, use_base_url=True):
        if use_base_url:
            self.page.goto(self.base_url + endpoint)
        else:
            self.page.goto(endpoint)
        return self

    @with_logging
    def reload(self) -> Response | None:
        with allure.step(f'Reloading page with url "{self.page.url}"'):
            return self.page.reload(wait_until='domcontentloaded')

    @with_logging
    @allure.step('Авторизация через логин/пароль: ' + '{login}/' + '{password}')
    def auth_by_login_password(self, login: str, password: str):
        self.page.wait_for_load_state()
        self.page.get_by_placeholder('Введите E-mail').fill(login)
        self.page.get_by_placeholder('Ваш пароль').fill(password)
        self.page.get_by_role('button', name='Войти').click()
        self.page.get_by_role('link', name='Список лотов').nth(0).wait_for()
        return self

    @with_logging
    @allure.step('Выход с секции через ссылку')
    def logout_by_link(self):
        self.page.goto('https://platform223-develop-corp-corp.roseltorg.tech/#logout')
        return self

    @with_logging
    @allure.step('Закрытие страницы, контекста, остановка trace')
    def close_page_and_context(self):
        try:
            self.context.tracing.stop(path=TRACE_FILE_DIR)
        except Exception:
            pass
        self.page.close()
        self.context.close()
