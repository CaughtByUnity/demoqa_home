from selenium.common import NoSuchElementException
from pages.base_page import BasePage


class SwagLabs(BasePage):
    def exist_element(self, locator):
        try:
            self.find_element(locator)
        except NoSuchElementException:
            return False
        return True
