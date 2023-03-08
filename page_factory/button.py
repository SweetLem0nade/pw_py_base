import glamor as allure

from page_factory.component import Component


class Button(Component):
    @property
    def type_of(self) -> str:
        return '[BUTTON]'

    def hover(self, **kwargs) -> None:
        with allure.step(f'Наведение курсора на {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.hover()

    def double_click(self, **kwargs):
        with allure.step(f'Дабл клик на {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.dblclick()
