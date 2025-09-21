from helpers import helper
from services import ServiceFactory


class TestBase:
    """
    Базовый класс для тестов.
    Сервисы создаются через фабрику.
    """

    def setup_method(self):
        """
        Метод настройки для каждого теста.
        Вызывается автоматически pytest перед каждым тестом.
        Используйте этот метод вместо __init__ для инициализации.
        """

    def teardown_method(self):
        """
        Метод очистки для каждого теста.
        Вызывается автоматически pytest после каждого теста.
        """

    @staticmethod
    def _get_user_data(user: str) -> tuple[str, str]:
        """
        Получает логин и роль пользователя из переменных окружения.
        Args:
            user: Наименование пользователя
        Returns:
            tuple: (login, role)
        """
        login = helper.get_user_from_env(user=user, key="login")
        role = helper.get_user_from_env(user=user, key="role")
        return login, role
