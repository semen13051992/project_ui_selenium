from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.locators import locators as loc


class ShopPage(BasePage):
    page_url = '/shop/category/desks-1'


    def waiting_load_filter(self, locator):
        wait = WebDriverWait(self.driver, 10)
        wait.until(
            EC.visibility_of_element_located(
                (locator)
            )
        )

    def choose_sorting_price_low_to_High(self):
        self.waiting_load_filter(loc.load_filter_loc)
        sort_by = self.find(loc.sort_by_loc)
        sort_by.click()
        price_low = self.find(loc.price_low_loc)
        price_low.click()

    def check_selected_sorting(self):
        price_low_text = self.find(loc.selected_sorting_loc).text
        selected_price_low = self.find(loc.price_low_loc).text
        assert selected_price_low.strip() in price_low_text.strip()

    def select_list(self):
        list = self.find(loc.list_loc)
        list.click()

    def scroll_product_desk_stand_with_screen(self):
        product = self.find(loc.product_loc)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", product)

    def check_product_is_displayed(self):
        product = self.find(loc.product_loc)
        assert product.is_displayed()

    def enter_text_in_search(self, text):
        self.waiting_load_filter(loc.load_filter_loc)
        searsh = self.find(loc.searsh_loc)
        searsh.send_keys(text)
        searsh.send_keys(Keys.ENTER)

    def check_number_found(self, text):
        found = self.find(loc.found_loc).text
        assert text in found

    def select_aluminum_from_filter(self):
        self.waiting_load_filter(loc.load_filter_loc)
        alumin = self.find(loc.aluminium_loc)
        alumin.click()

    def check_clear_filters_is_displayed(self):
        clear_filters = self.find(loc.clear_filters_loc)
        assert clear_filters.is_displayed()

    def check_filters_text(self):
        filters_text = self.find(loc.filters_loc).text
        assert filters_text == 'Clear Filters'

    def check_text_price_min(self):
        self.waiting_load_filter(loc.load_filter_loc)
        price_min_text = self.find(loc.price_min_loc).text
        assert price_min_text == '$ 85.00'

    def check_text_price_max(self):
        self.waiting_load_filter(loc.load_filter_loc)
        price_max_text = self.find(loc.price_max_loc).text
        assert price_max_text == '$ 4,000.00'
