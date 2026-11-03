from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import locators as loc


class ProductPage(BasePage):
    page_url = '/shop/furn-9999-office-design-software-7?category=9'


    def verify_product_name_text_loc_is(self, text):
        assert self.verify_element_text(loc.product_name,text)


    def verify_product_price_is_displayed(self):
        price = self.find(loc.product_price)
        assert price.is_displayed()


    def selecting_number_products(self, text):
        quantities = self.find(loc.product_quantities)
        quantities.clear()
        quantities.send_keys(text)
        add = self.find(loc.add_to_cart)
        add.click()


    def verify_product_quantities(self, text):
        wait = WebDriverWait(self.driver, 10)

        wait.until(
            EC.visibility_of_element_located(
                loc.basket2
            )
        )
        assert self.verify_element_text(loc.basket2, text)