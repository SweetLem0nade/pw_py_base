import glamor as allure

from playwright.sync_api import expect

from page_factory.component import Component


class Input(Component):
    @property
    def type_of(self) -> str:
        return '[INPUT]'

    def fill(self, value: str, validate_value=False, **kwargs):
        with allure.step(f'Заполнение {self.type_of} "{self.name}" значением "{value}"'):
            locator = self.get_locator(**kwargs)
            locator.fill(value)

            if validate_value:
                self.should_have_value(value, **kwargs)

    def should_have_value(self, value: str, **kwargs):
        with allure.step(f'Проверка что {self.type_of} "{self.name}" имеет значение "{value}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_have_value(value)
