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

    @staticmethod
    def create_service(service_type: str, service_factory: ServiceFactory):
        """
        Метод для создания сервисов через фабрику.
        Args:
            service_type: Тип сервиса
            service_factory: Экземпляр ServiceFactory.
        Returns:
            Сервис нужного типа.
        Raises:
            ValueError: Если тип сервиса неизвестен.
        """
        SERVICE_REGISTRY = {
            "auth": "AuthService",
            "procedure": "ProcedureService",
            "grid": "GridService",
            "sign": "SignService",
        }

        if service_type not in SERVICE_REGISTRY:
            raise ValueError(f"Неизвестный тип сервиса: {service_type}")

        # Динамически импортируем класс сервиса (чтобы избежать circular imports)
        class_name = SERVICE_REGISTRY[service_type]
        module = __import__(f"services.{class_name.lower()}", fromlist=[class_name])
        service_class = getattr(module, class_name)

        return service_factory.create(service_class)
