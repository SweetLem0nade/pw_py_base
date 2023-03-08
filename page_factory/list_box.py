import glamor as allure
from page_factory.component import Component


class ListBox(Component):
    @property
    def type_of(self) -> str:
        return '[LIST BOX]'
