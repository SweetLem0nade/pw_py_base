import glamor as allure
import pytest

from data.parameters import params
from helpers.loguru_decorator import with_logging
from tests.base_test import TestBase


@allure.epic("UI - Авторизация")
class TestAuthTypesCheck(TestBase):
    @allure.feature("Проверка авторизации через логин и пароль")
    @allure.story("2 пользователя: заказчик и поставщик")
    @allure.severity("BLOCKER")  # BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL
    @with_logging
    @pytest.mark.parametrize(**params.auth_by_customer_by_supplier)
    @pytest.mark.smoke
    def test01_auth_by_login_password(self, user: str):
        login, role = self._get_user_data(user)

        allure.dynamic.description(
            f'Авторизация через логин и пароль под ролью "{role}" \n'
            f'Пользователь "{login}" \n'
            "Выход из секции через кнопку выхода"
        )
        self.auth_elk_page.open_auth_page()
        self.auth_elk_page.auth_by_login_password(user=user)
        self.procedures_grid_page.header.sidebar_right.logout()
        self.auth_elk_page.is_auth_page_opened()

    @allure.feature("Проверка авторизации через админку (Back office)")
    @allure.story("2 пользователя: администратор и оператор")
    @allure.severity("CRITICAL")
    @with_logging
    @pytest.mark.parametrize(**params.auth_bo_by_admin_by_operator)
    @pytest.mark.smoke
    def test02_auth_by_back_office(self, user: str):
        login, role = self._get_user_data(user)

        allure.dynamic.description(
            f'Авторизация в Back Office под ролью "{role}" \n'
            f'Пользователь "{login}" \n'
            "Выход из секции через кнопку выхода"
        )
        self.auth_bo_page.open_bo_auth_page()
        self.auth_bo_page.auth_by_bo(user=user)
        self.procedures_grid_page.header.sidebar_right.logout()
        self.auth_bo_page.is_auth_bo_page_opened()

    @allure.feature("Проверка авторизации через ЕРУЗ")
    @allure.story("1 пользователь: поставщик")
    @allure.severity("BLOCKER")
    @with_logging
    @pytest.mark.parametrize(**params.auth_eruz_by_supplier)
    @pytest.mark.smoke
    def test03_auth_by_eruz(self, user: str):
        login, role = self._get_user_data(user)

        allure.dynamic.description(
            f'Авторизация через ЕРУЗ под ролью "{role}" \n'
            f'Пользователь "{login}" \n'
            "Выход из секции через кнопку выхода"
        )
        self.auth_elk_page.open_auth_page()
        self.auth_elk_page.is_auth_page_opened()
        self.auth_elk_page.click_eruz_button()
        self.auth_eruz_page.auth_by_eruz(user=user)
        self.procedures_grid_page.header.sidebar_right.logout()
        self.auth_elk_page.is_auth_page_opened()


# TODO: вход через ЭП
