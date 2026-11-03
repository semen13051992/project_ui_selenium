import pytest


@pytest.mark.shop
def test_clear_filters_is_displayed(shop_page):
    shop_page.open_page()
    shop_page.select_aluminum_from_filter()
    shop_page.verify_clear_filters_is_displayed()


@pytest.mark.shop
def test_filters_text(shop_page):
    shop_page.open_page()
    shop_page.select_aluminum_from_filter()
    shop_page.verify_filters_text('Clear Filters')


@pytest.mark.shop
def test_search_valid_product_returns_results(shop_page):
    shop_page.open_page()
    shop_page.enter_text_in_search('Office')
    shop_page.verify_number_found('1')


@pytest.mark.shop
def test_sort_by(shop_page):
    shop_page.open_page()
    shop_page.choose_sorting_price_low_to_high()
    shop_page.verify_selected_sorting()


@pytest.mark.shop
def test_scroll_to_product(shop_page):
    shop_page.open_page()
    shop_page.select_list()
    shop_page.scroll_product_desk_stand_with_screen()
    shop_page.verify_product_is_displayed()


@pytest.mark.shop
def test_price_min_sorting_price_low_to_high(shop_page):
    shop_page.open_page()
    shop_page.choose_sorting_price_low_to_high()
    shop_page.verify_text_price_the_first_itemt('85.00')