import glamor as allure
import pytest

from data.parameters import params
from helpers import helper
from helpers.loguru_decorator import with_logging
from pages.auth.auth_bo.auth_bo_page import AuthBackOfficePage
from pages.auth.auth_elk.auth_elk_page import AuthElkPage
from pages.auth.auth_eruz.auth_eruz_page import AuthEruzPage
from pages.grid.procedures_grid import ProceduresPage


@allure.epic('UI - Авторизация')
class TestAuthTypesCheck:

    @allure.feature('Проверка авторизации через логин и пароль')
    @allure.story('2 пользователя: заказчик и поставщик')
    @allure.severity('BLOCKER')  # BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL
    @with_logging
    @pytest.mark.parametrize(**params.auth_by_customer_by_supplier)
    @pytest.mark.smoke
    def test01_auth_by_login_password(
        self,
        user: str,
        auth_elk_page: AuthElkPage,
        procedures_page: ProceduresPage
    ):
        allure.dynamic.description(
            f'Авторизация под ролью "{helper.get_user_from_json(user=user, key="role")}" \n' +
            f'Пользователь "{helper.get_user_from_json(user=user, key="login")}" \n' +
            'Выход из секции через кнопку выхода'
        )
        auth_elk_page.auth_by_login_password(
            user=user
        )
        procedures_page.header.sidebar_right.logout()
        auth_elk_page.is_auth_page_opened()

    @allure.feature('Проверка авторизации через админку (Back office)')
    @allure.story('2 пользователя: администратор и оператор')
    @allure.severity('CRITICAL')
    @with_logging
    @pytest.mark.parametrize(**params.auth_bo_by_admin_by_operator)
    @pytest.mark.smoke
    def test02_auth_by_back_office(
        self,
        user: str,
        auth_bo_page: AuthBackOfficePage,
        procedures_page: ProceduresPage
    ):
        allure.dynamic.description(
            f'Авторизация под ролью "{helper.get_user_from_json(user=user, key="role")}" \n' +
            f'Пользователь "{helper.get_user_from_json(user=user, key="login")}" \n' +
            'Выход из секции через кнопку выхода'
        )
        auth_bo_page.auth_by_back_office(
            user=user
        )
        procedures_page.header.sidebar_right.logout()
        auth_bo_page.is_auth_bo_page_opened()

    @allure.feature('Проверка авторизации через ЕРУЗ')
    @allure.story('1 пользователь: поставщик')
    @allure.severity('BLOCKER')
    @with_logging
    @pytest.mark.parametrize(**params.auth_eruz_by_supplier)
    @pytest.mark.smoke
    def test03_auth_by_eruz(
        self,
        user: str,
        auth_elk_page: AuthElkPage,
        auth_eruz_page: AuthEruzPage,
        procedures_page: ProceduresPage
    ):
        allure.dynamic.description(
            f'Авторизация ЕРУЗ под ролью "{helper.get_user_from_json(user=user, key="role")}" \n' +
            f'Пользователь "{helper.get_user_from_json(user=user, key="login")}" \n' +
            'Выход из секции через кнопку выхода'
        )
        auth_elk_page.is_auth_page_opened()
        auth_elk_page.click_eruz_button()
        auth_eruz_page.auth_by_eruz(
            user=user
        )
        procedures_page.header.sidebar_right.logout()
        auth_elk_page.is_auth_page_opened()

# TODO: вход через ЭП
