import glamor as allure
from page_factory.component import Component


class Link(Component):
    @property
    def type_of(self) -> str:
        return '[LINK]'
