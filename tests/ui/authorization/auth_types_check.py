import glamor as allure
import pytest

from data.parameters.params import ADMIN_OPERATOR_PARAMS, CUSTOMER1_SUPPLIER6_PARAMS, SUPPLIER1_PARAMS
from helpers.loguru_decorator import with_logging
from services.auth_service import AuthService


@allure.epic("UI - Авторизация")
class TestAuthTypesCheck:
    @allure.feature("Проверка авторизации через логин и пароль")
    @allure.story("2 пользователя: заказчик и поставщик")
    @allure.severity("BLOCKER")  # BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL
    @with_logging
    @pytest.mark.parametrize(*CUSTOMER1_SUPPLIER6_PARAMS)
    @pytest.mark.smoke
    def test01_auth_by_elk(self, service_factory, user):
        allure.dynamic.description(
            f'Авторизация через логин и пароль под ролью "{user.role.value}" \n'
            f'Пользователь "{user.login}" \n'
            "Выход из секции через кнопку выхода"
        )
        auth_service = service_factory.create(AuthService)
        auth_service.auth_by_elk(user=user)
        auth_service.logout_by_sidebar()

    @allure.feature("Проверка авторизации через админку (Back office)")
    @allure.story("2 пользователя: администратор и оператор")
    @allure.severity("CRITICAL")
    @with_logging
    @pytest.mark.parametrize(*ADMIN_OPERATOR_PARAMS)
    @pytest.mark.smoke
    def test02_auth_by_back_office(self, service_factory, user):
        allure.dynamic.description(
            f'Авторизация в Back Office под ролью "{user.role.value}" \n'
            f'Пользователь "{user.login}" \n'
            "Выход из секции через кнопку выхода"
        )
        auth_service = service_factory.create(AuthService)
        auth_service.auth_by_bo(user=user)
        auth_service.logout_bo_by_sidebar()

    @allure.feature("Проверка авторизации через ЕРУЗ")
    @allure.story("1 пользователь: поставщик")
    @allure.severity("BLOCKER")
    @with_logging
    @pytest.mark.parametrize(*SUPPLIER1_PARAMS)
    @pytest.mark.smoke
    def test03_auth_by_eruz(self, service_factory, user):
        allure.dynamic.description(
            f'Авторизация через ЕРУЗ под ролью "{user.role.value}" \n'
            f'Пользователь "{user.login}" \n'
            "Выход из секции через кнопку выхода"
        )
        auth_service = service_factory.create(AuthService)
        auth_service.auth_by_eruz(user=user)
        auth_service.logout_by_sidebar()


# TODO: вход через ЭП
