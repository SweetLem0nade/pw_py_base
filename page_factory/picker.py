import glamor as allure

from page_factory.component import Component


class Picker(Component):
    @property
    def type_of(self) -> str:
        return '[PICKER]'
