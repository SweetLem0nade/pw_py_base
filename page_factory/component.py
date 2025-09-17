from abc import ABC, abstractmethod

import glamor as allure
from playwright.sync_api import Locator, Page, expect


class Component(ABC):
    def __init__(self, page: Page, name: str, locator: str | Locator) -> None:
        self.page = page
        self.name = name
        self.locator = locator

    @property
    @abstractmethod
    def type_of(self) -> str:
        return "[COMPONENT]"

    def get_locator(self, **kwargs) -> Locator:
        locator = self.locator.format(**kwargs)
        return self.page.locator(locator)

    def get_locator_first(self, **kwargs) -> Locator:
        locator = self.locator.format(**kwargs)
        return self.page.locator(locator).first

    def get_locator_nth(self, index: int, **kwargs) -> Locator:
        locator = self.locator.format(**kwargs)
        return self.page.locator(locator).nth(index=index)

    def click(self, **kwargs) -> None:
        with allure.step(f'Клик по {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.click()

    def wait_for(self, **kwargs) -> None:
        with allure.step(f'Ожидание видимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.wait_for()

    def wait_with_timeout(self, timeout, **kwargs) -> None:
        with allure.step(f'Ожидание видимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.wait_for(timeout=timeout)

    def wait_for_hidden(self, **kwargs) -> None:
        with allure.step(f'Ожидание невидимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.wait_for(state="hidden")

    def wait_for_nth(self, index: int, **kwargs) -> None:
        with allure.step(f'Ожидание видимости {self.type_of} с названием "{self.name}" и индексом [{index}]'):
            locator = self.get_locator_nth(index=index, **kwargs)
            locator.wait_for()

    def should_be_visible(self, **kwargs) -> None:
        with allure.step(f'Проверка видимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_be_visible()

    def is_visible(self, **kwargs) -> bool:
        with allure.step(f'Проверка видимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            return locator.is_visible()

    def is_hidden(self, **kwargs) -> bool:
        with allure.step(f'Проверка невидимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            return locator.is_hidden()

    def should_be_visible_nth(self, index: int, **kwargs) -> None:
        with allure.step(f'Проверка видимости {self.type_of} с названием "{self.name}" и индексом [{index}]'):
            locator = self.get_locator_nth(index=index, **kwargs)
            expect(locator).to_be_visible()

    def should_not_be_visible(self, **kwargs) -> None:
        with allure.step(f'Проверка невидимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).not_to_be_visible()

    def should_not_be_visible_nth(self, index: int, **kwargs) -> None:
        with allure.step(f'Проверка невидимости {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator_nth(index=index, **kwargs)
            expect(locator).not_to_be_visible()

    def should_be_disabled(self, **kwargs) -> None:
        """
        Element is disabled if it has "disabled" attribute or is disabled via 'aria-disabled'.
        Note that only native control elements such as HTML [button, input, select, textarea, option, optgroup]
        Which can be disabled by setting "disabled" attribute
        """
        with allure.step(f'Проверка что {self.type_of} с названием "{self.name} заблокирован"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_be_disabled()

    def should_be_enabled(self, **kwargs) -> None:
        with allure.step(f'Проверка что {self.type_of} с названием "{self.name}" не заблокирован'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_be_enabled()

    def should_be_editable(self, **kwargs) -> None:
        with allure.step(f'Проверка доступности редактирования {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_be_editable()

    def should_have_text(self, text: str, **kwargs) -> None:
        with allure.step(f'Проверка наличия текста в {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_have_text(text)

    def should_contain_text(self, text: str, **kwargs) -> None:
        with allure.step(f'Проверка наличия текста в {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_contain_text(text)

    def get_inner_text(self, **kwargs) -> str:
        with allure.step(f'Получение текста из {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            return locator.inner_text()
