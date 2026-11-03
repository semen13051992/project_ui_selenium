import pytest


@pytest.mark.product_page
def test_product_name(product_page):
    product_page.open_page()
    product_page.verify_product_name_text_loc_is('Office Design Software')


@pytest.mark.product_page
def test_product_price_is_displayed(product_page):
    product_page.open_page()
    product_page.verify_product_price_is_displayed()


@pytest.mark.product_page
def test_product_quantities(product_page):
    product_page.open_page()
    product_page.selecting_number_products('3')
    product_page.verify_product_quantities('3')