from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import locators as loc


class CartPage(BasePage):
    page_url = '/shop/cart'


    def going_to_authorization_in_new_tab(self):
        button = self.find(loc.text_button_loc)
        ActionChains(self.driver).key_down(Keys.CONTROL).click(button).key_up(Keys.CONTROL).perform()
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])


    def fill_login_form(self, login, password):
        email_field = self.find(loc.email_field_loc)
        password_field = self.find(loc.password_field_loc)
        button = self.find(loc.button_loc)
        email_field.send_keys(login)
        password_field.send_keys(password)
        button.click()


    def verify_text_alert(self, text):
        wait = WebDriverWait(self.driver, 10000)
        wait.until(
            EC.visibility_of_element_located(
                (loc.allert_loc)
            )
        )
        assert self.verify_element_text(loc.allert_loc, text)


    def verify_text_display_tel_loc_is(self, text):
        #a = self.verify_element_text(loc.text_tel_loc, text)
        assert self.verify_element_text(loc.text_tel_loc, text)
        text = self.find(loc.text_button_loc)
        assert text.is_displayed()


    def verify_text_button_sign_in(self, text):
        assert self.verify_element_text(loc.text_button_loc, text)


    def verify_text_display_button_sign_in(self, text):
        assert self.verify_element_text(loc.text_button_loc, text)
        button = self.find(loc.text_button_loc)
        assert button.is_displayed()