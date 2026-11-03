from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from pages.locators import locators as loc


class ShopPage(BasePage):
    page_url = '/shop/category/desks-1'


    def choose_sorting_price_low_to_high(self):
        self.wait_for_element_visible(loc.load_filter_loc)
        sort_by = self.find(loc.sort_by_loc)
        sort_by.click()
        price_low = self.find(loc.price_low_loc)
        price_low.click()


    def verify_selected_sorting(self):
        price_low_text = self.find(loc.selected_sorting_loc).text
        selected_price_low = self.find(loc.price_low_loc).text
        assert selected_price_low.strip() in price_low_text.strip()


    def select_list(self):
        list = self.find(loc.list_loc)
        list.click()


    def scroll_product_desk_stand_with_screen(self):
        product = self.find(loc.product_loc)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", product)


    def verify_product_is_displayed(self):
        product = self.find(loc.product_loc)
        assert product.is_displayed()


    def enter_text_in_search(self, text):
        self.wait_for_element_visible(loc.load_filter_loc)
        searsh = self.find(loc.searsh_loc)
        searsh.send_keys(text)
        searsh.send_keys(Keys.ENTER)


    def verify_number_found(self, text):
        assert self.verify_element_text(loc.found_loc, text)


    def select_aluminum_from_filter(self):
        self.wait_for_element_visible(loc.load_filter_loc)
        alumin = self.find(loc.aluminium_loc)
        alumin.click()


    def verify_clear_filters_is_displayed(self):
        clear_filters = self.find(loc.clear_filters_loc)
        assert clear_filters.is_displayed()


    def verify_filters_text(self, text):
        assert self.verify_element_text(loc.filters_loc, text)


    def verify_text_price_the_first_itemt(self, text):
        self.wait_for_element_visible(loc.first_itemt)
        assert self.verify_element_text(loc.first_itemt, text)