import glamor as allure
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

import settings
from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.input import Input
from pages.auth.auth_bo.text import auth_page_bo_text
from pages.base_page.base_page import BasePage
from pages.grid.procedures_grid import ProceduresPage


class AuthBackOfficePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.procedures_page = ProceduresPage(page)

        self.__login_bo_input = Input(
            page=page,
            locator='//input[@id="username"]',
            name=auth_page_bo_text.INPUT_PLACEHOLDER_LOGIN,
        )
        self.__password_bo_input = Input(
            page=page,
            locator='//input[@id="password"]',
            name=auth_page_bo_text.INPUT_PLACEHOLDER_PASSWORD,
        )
        self.__login_bo_button = Button(
            page=page,
            locator='//button[@type="submit"]',
            name=auth_page_bo_text.BUTTON_LOGIN,
        )

    @with_logging
    def open_bo_auth_page(self) -> None:
        self.page.goto(settings.BASE_AUTH_BO_CORP_URL)

    @with_logging
    def is_auth_bo_page_opened(self) -> None:
        with allure.step(f"Проверка открытия страницы: {auth_page_bo_text.TITLE_AUTH_BO_PAGE}"):
            self.page.wait_for_url(settings.BASE_AUTH_BO_CORP_URL)
            self.__login_bo_input.should_be_visible()
            self.__password_bo_input.should_be_visible()
            self.__login_bo_button.should_be_visible()
            assert self.page.title() == f"{auth_page_bo_text.TITLE_AUTH_BO_PAGE}"

    @with_logging
    def auth_by_back_office(self, user: str) -> None:
        login = helper.get_user_from_env(user=user, key="login")
        password = helper.get_user_from_env(user=user, key="password")
        with allure.step(f'Авторизация в Back Office: "{login} / {password}"'):
            self.is_auth_bo_page_opened()
            self.__login_bo_input.fill(login)
            self.__password_bo_input.fill(password)
            self.__login_bo_button.click()
            self.page.wait_for_url(settings.BASE_AUTH_BO_CORP_URL)
            self.page.wait_for_load_state(state="networkidle")
            for i in range(2):
                try:
                    with allure.step(f"Проверка появления диалогового окна {i + 1} после авторизации "):
                        self.alert_dialog.alert_dialog_title.wait_with_timeout(timeout=3000)
                        with allure.step(f"Диалоговое окно {i + 1} найдено, закрытие"):
                            self.alert_dialog.wait_alert_dialog_click_close()
                            self.page.wait_for_load_state(state="networkidle")
                except PlaywrightTimeoutError:
                    with allure.step(f"Диалоговое окно {i + 1} не найдено, выход из цикла"):
                        break

            assert (
                self.page.title() == settings.BASE_STAND_PAGE_TITLE
            ), f"Ожидаемый текст: '{settings.BASE_STAND_PAGE_TITLE}', Фактический текст :'{self.page.title()}'"
