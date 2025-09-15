import glamor as allure

from page_factory.component import Component


class Radio(Component):
    @property
    def type_of(self) -> str:
        return "[RADIO]"

    def set_checked(self, checked: bool, **kwargs):
        """
         Doesn't simulate user interaction with a checkbox.
         Directly sets the state of the checkbox to the specified value.
        :param checked:bool: Set the checkbox to checked or unchecked
        """

        with allure.step(f'Изменение статуса {self.type_of} с названием "{self.name}" на "{checked}"'):
            locator = self.get_locator(**kwargs)
            locator.set_checked(checked)

    def check(self, **kwargs):
        """
        Simulate user checking on a checkbox.
        Toggles the checkbox state to checked
        """
        with allure.step(f'Выбор радиобаттона {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            locator.check()
            return locator.is_checked()

    def is_checked(self, **kwargs):
        """
        Check if a checkbox is currently checked or not
        Returns a Boolean
        """
        with allure.step(f'Проверка статуса {self.type_of} с названием "{self.name}"'):
            locator = self.get_locator(**kwargs)
            return locator.is_checked()
