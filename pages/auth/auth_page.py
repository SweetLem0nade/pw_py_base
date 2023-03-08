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

        self.email_input = Input(
            page=page,
            locator='//input[@id="email"]',
            name='Введите E-mail'
        )
        self.password_input = Input(
            page=page,
            locator='//input[@id="password"]',
            name='Ваш пароль'
        )
        self.login_button = Button(
            page=page,
            locator='//button[@id="password-submit-button"]',
            name='Войти'
        )
        self.roseltorg_image = Image(
            page=page,
            locator=f'//img[@alt="{auth_page_text.ROSELTORG_IMG}"]',
            name=auth_page_text.ROSELTORG_IMG
        )

    def is_auth_page_opened(self) -> None:
        self.page.wait_for_load_state(state='networkidle')
        self.roseltorg_image.wait_for()
        self.email_input.should_be_visible()
        self.password_input.should_be_visible()
        self.login_button.should_be_visible()

    @with_logging
    def auth_by_login_password(self, user: str) -> None:
        login = helper.get_user_data(user)[0]
        password = helper.get_user_data(user)[1]
        with allure.step(f'Авторизация через логин/пароль "{login}/{password}"'):
            self.is_auth_page_opened()
            self.email_input.fill(login, validate_value=True)
            self.password_input.fill(password, validate_value=True)
            self.login_button.click()
            if not self.procedures_page.lot_list_link.wait_for_nth(0):
                self.common_dialog.alert_dialog_apply()
            self.procedures_page.lot_list_link.wait_for_nth(0)
