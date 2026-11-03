from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    base_url = 'http://testshop.qa-practice.com'
    page_url = None


    def __init__(self, driver: WebDriver):
        self.driver = driver


    def open_page(self):
        if self.page_url:
            self.driver.get(f'{self.base_url}{self.page_url}')
        else:
            raise NotImplementedError('Page can not be opened for this page class')


    def find(self, locator: tuple):
        return self.driver.find_element(*locator)


    def find_all(self, locator: tuple):
        return self.driver.find_elements(*locator)


    def verify_element_text(self, locator: tuple, expected_text):
        text = str(self.find(locator).text)
        return expected_text in text.strip()


    def verify_elements_text(self, locator1: tuple, locator2: tuple):
        text1 = self.find(locator1).text
        text2 = self.find(locator2).text
        return text1.strip() in text2.strip()


    def wait_for_element_visible(self, locator):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.visibility_of_element_located(
                (locator)
            )
        )