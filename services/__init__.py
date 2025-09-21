from typing import Dict, Type, TypeVar

from playwright.sync_api import Page

T = TypeVar("T")


class ServiceFactory:
    """
    Фабрика сервисов с кэшированием экземпляров.
    """

    def __init__(self, page: Page):
        self._page = page
        self._cache: Dict[Type, object] = {}  # Кэш для сервисов

    def create(self, service_class: Type[T], use_cache: bool = True, **kwargs) -> T:
        """
        Создает экземпляр сервиса с опциональным кэшированием.
        Args:
            service_class: Класс сервиса (например, AuthService).
            use_cache: Если True, возвращает закэшированный экземпляр (если есть).
            **kwargs: Дополнительные аргументы для конструктора сервиса.
        Returns:
            Экземпляр запрошенного сервиса.
        """
        if use_cache and service_class in self._cache:
            return self._cache[service_class]

        # Создаем экземпляр сервиса
        instance = service_class(self._page, **kwargs)

        if use_cache:
            self._cache[service_class] = instance

        return instance

    def clear_cache(self):
        """Очищает кэш сервисов. Полезно между тестами для изоляции."""
        self._cache.clear()


# Фабрика по умолчанию (может быть переопределена в тестах)
def create_service_factory(page: Page) -> ServiceFactory:
    return ServiceFactory(page)
