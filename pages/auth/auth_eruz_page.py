import glamor as allure
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

import settings
from helpers import helper
from helpers.loguru_decorator import with_logging
from page_factory.button import Button
from page_factory.input import Input
from pages.auth.text import auth_eruz_page_text
from pages.base_page.base_page import BasePage
from pages.grid.procedures_grid_page import ProceduresGridPage


class AuthEruzPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.procedures_page = ProceduresGridPage(page)

        self.__login_eruz_input = Input(
            page=page,
            locator='//input[@id="login"]',
            name=auth_eruz_page_text.INPUT_PLACEHOLDER_LOGIN,
        )
        self.__password_eruz_input = Input(
            page=page,
            locator='//input[@id="password"]',
            name=auth_eruz_page_text.INPUT_PLACEHOLDER_PASSWORD,
        )
        self.__login_eruz_button = Button(
            page=page,
            locator='//button[.=" Войти "]',
            name=auth_eruz_page_text.BUTTON_LOGIN,
        )

    # ERUZ

    def is_auth_eruz_page_opened(self) -> None:
        with allure.step(f"Проверка открытия страницы: {auth_eruz_page_text.TITLE_ERUZ_PAGE}"):
            self.page.wait_for_url(settings.BASE_AUTH_ERUZ_CORP_URL)
            self.__login_eruz_input.should_be_visible()
            self.__password_eruz_input.should_be_visible()
            self.__login_eruz_button.should_be_visible()
            assert self.page.title() == f"{auth_eruz_page_text.TITLE_ERUZ_PAGE}"

    @with_logging
    def auth_by_eruz(self, user: str) -> None:
        login = helper.get_user_from_env(user=user, key="login")
        password = helper.get_user_from_env(user=user, key="password")
        with allure.step(f'Авторизация через логин/пароль "{login} / {password}"'):
            self.__login_eruz_input.fill(login)
            self.__password_eruz_input.fill(password)
            self.__login_eruz_button.click()
            self.page.wait_for_url(settings.BASE_CORP_URL)
            self.page.wait_for_load_state(state="networkidle")
            for attempt in range(1, 3):
                try:
                    with allure.step(f"⏳ Ожидание диалогового окна #{attempt}"):
                        self.alert_dialog.alert_dialog_title.wait_with_timeout(timeout=3000)
                        with allure.step(f"⏳ Закрытие диалогового окна #{attempt}"):
                            self.alert_dialog.wait_alert_dialog_click_close()
                            self.page.wait_for_load_state(state="networkidle")
                except PlaywrightTimeoutError:
                    with allure.step(f"❌ Диалоговое окно #{attempt} не найдено, завершение проверки"):
                        break

            actual_title = self.page.title()
            expected_title = settings.BASE_STAND_PAGE_TITLE
            assert actual_title == expected_title, (
                f"❌ Заголовок страницы не совпадает. " f"Ожидалось: '{expected_title}', " f"Получено: '{actual_title}'"
            )
