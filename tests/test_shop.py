import pytest

@pytest.mark.regression
def test_clear_filters_is_displayed(shop_page):
    shop_page.open_page()
    shop_page.select_aluminum_from_filter()
    shop_page.check_clear_filters_is_displayed()

@pytest.mark.regression
def test_filters_text(shop_page):
    shop_page.open_page()
    shop_page.select_aluminum_from_filter()
    shop_page.check_filters_text()

@pytest.mark.regression
def test_filter_price_min(shop_page):
    shop_page.open_page()
    shop_page.check_text_price_min()

@pytest.mark.regression
def test_filter_price_max(shop_page):
    shop_page.open_page()
    shop_page.check_text_price_max()

@pytest.mark.regression
def test_search(shop_page):
    shop_page.open_page()
    shop_page.enter_text_in_search('Office')
    shop_page.check_number_found('1')

@pytest.mark.regression
def test_sort_by(shop_page):
    shop_page.open_page()
    shop_page.choose_sorting_price_low_to_High()
    shop_page.check_selected_sorting()

@pytest.mark.regression
def test_scroll_to_product(shop_page):
    shop_page.open_page()
    shop_page.select_list()
    shop_page.scroll_product_desk_stand_with_screen()
    shop_page.check_product_is_displayed()
