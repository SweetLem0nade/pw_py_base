import glamor as allure
from playwright.sync_api import expect

from page_factory.component import Component


class Input(Component):  # [Input, Textarea]
    @property
    def type_of(self) -> str:
        return "[INPUT]"

    def fill(
        self,
        value: str,
        validate_value: bool = True,
        press_enter: bool = None,
        **kwargs,
    ):
        with allure.step(f'Заполнение {self.type_of} "{self.name}" значением "{value}"'):
            locator = self.get_locator(**kwargs)
            locator.fill(value)

            if validate_value:
                self.should_have_value(value, **kwargs)
            if press_enter:
                self.page.keyboard.press("Enter")

    def fill_with_enter(
        self,
        value: str,
        validate_value: bool = True,
        press_enter: bool = True,
        **kwargs,
    ):
        with allure.step(f'Заполнение {self.type_of} "{self.name}" значением "{value}"'):
            locator = self.get_locator(**kwargs)
            locator.fill(value)

            if validate_value:
                self.should_have_value(value, **kwargs)
            if press_enter:
                self.page.keyboard.press("Enter")

    def should_have_value(self, value: str, **kwargs):
        with allure.step(f'Проверка что {self.type_of} "{self.name}" имеет значение "{value}"'):
            locator = self.get_locator(**kwargs)
            expect(locator).to_have_value(value)

    def double_click(self, **kwargs):
        with allure.step(f'Дабл клик на {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.dblclick()

    def upload(self, file_path: str, **kwargs):
        with allure.step(f'Приложить файл {file_path} в {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.set_input_files(file_path)
