import pytest

@pytest.mark.regression
def test_product_name(product_page):
    product_page.open_page()
    product_page.check_text_product_name_loc_is('Office Design Software')

@pytest.mark.regression
def test_product_price_is_displayed(product_page):
    product_page.open_page()
    product_page.check_product_price_is_displayed()

@pytest.mark.regression
def test_product_quantities(product_page):
    product_page.open_page()
    product_page.selecting_number_products('3')
    product_page.check_product_quantities('3')
