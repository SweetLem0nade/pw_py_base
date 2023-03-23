import time

import glamor as allure
from playwright.sync_api import Page

from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.image import Image
from page_factory.input import Input
from pages.auth.text import auth_page_text
from pages.base_page import BasePage
from pages.procedures.procedures_page import ProceduresPage


class AuthPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.procedures_page = ProceduresPage(page)

        self.__email_input = Input(
            page=page,
            locator='//input[@id="email"]',
            name='Введите E-mail'
        )
        self.__password_input = Input(
            page=page,
            locator='//input[@id="password"]',
            name='Ваш пароль'
        )
        self.__login_button = Button(
            page=page,
            locator='//button[@id="password-submit-button"]',
            name='Войти'
        )
        self.__roseltorg_image = Image(
            page=page,
            locator=f'//img[@alt="{auth_page_text.ROSELTORG_IMG}"]',
            name=auth_page_text.ROSELTORG_IMG
        )

    def __is_auth_page_opened(self) -> None:
        self.page.wait_for_load_state(state='networkidle')
        self.__roseltorg_image.wait_for()
        self.__email_input.should_be_visible()
        self.__password_input.should_be_visible()
        self.__login_button.should_be_visible()
        assert self.page.title() == 'Единый личный кабинет «Росэлторг»'

    @with_logging
    def auth_by_login_password(self, user: str) -> None:
        login = helper.get_user_from_json(user=user, key='login')
        password = helper.get_user_from_json(user=user, key='password')
        with allure.step(f'Авторизация через логин/пароль "{login}/{password}"'):
            self.__is_auth_page_opened()
            self.__email_input.fill(login)
            self.__password_input.fill(password)
            self.__login_button.click()
            self.page.wait_for_load_state(state='load')
            if self.procedures_page.lot_list_link.should_not_be_visible_nth(0):
                self.common_dialog.alert_dialog_apply()
            self.procedures_page.lot_list_link.wait_for_nth(0)
            assert self.page.title() == 'Корпоративные закупки :: Единая Электронная Торговая Площадка'
