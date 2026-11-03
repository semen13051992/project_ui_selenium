from selenium.webdriver.common.by import By

text_tel_loc = (By.CSS_SELECTOR,'#o_main_nav .o_force_ltr')
text_button_loc = (By.CSS_SELECTOR,'#o_main_nav .btn.btn-outline-secondary')
email_field_loc = (By.ID, 'login')
password_field_loc = (By.ID, 'password')
button_loc = (By.CSS_SELECTOR, '.clearfix .btn')
allert_loc = (By.CSS_SELECTOR, '.alert.alert-danger')

product_name = (By.XPATH,'//*[@id="product_details"]//h1')
product_price = (By.CSS_SELECTOR,'#product_details .oe_price .oe_currency_value')
product_quantities = (By.CSS_SELECTOR, '#o_wsale_cta_wrapper .form-control')
add_to_cart = (By.CSS_SELECTOR, '#add_to_cart_wrap')
basket = (By.CSS_SELECTOR, "#o_main_nav sup.my_cart_quantity")
basket2 = (By.XPATH,'//*[@id="o_main_nav"]//sup[contains(text(),"3")]')

clear_filters_loc = (By.XPATH, '//*[@class="mx-auto"]')
load_filter_loc = (By.XPATH,
    '//*[@id="o_wsale_price_range_option"]//*[@class="multirange-wrapper position-relative mb-5 visible"]')
aluminium_loc = (By.XPATH, '//*[@id="products_grid_before"]//*[text() = "Aluminium"]')
filters_loc = (By.XPATH,'//*[@class="mx-auto"]')
price_min_loc = (By.XPATH,
    '//*[@id="products_grid_before"]//*[@class="multirange-min position-absolute opacity-75 opacity-100-hover mt-1"]')
price_max_loc = (By.XPATH,'//*[@id="products_grid_before"]'
    '//*[@class="multirange-max position-absolute opacity-75 opacity-100-hover mt-1 end-0"]')
searsh_loc = (By.XPATH,'//*[@class="search-query form-control oe_search_box border-0 bg-light border-0 text-bg-light"]')
found_loc = (By.XPATH,'//*[@id="products_grid"]//*[@class="oe_search_found"]/small')
sort_by_loc = (By.XPATH, '//*[@class="d-none d-lg-inline"]')
price_low_loc = (By.XPATH, '//*[@class="dropdown-item"]//*[text()="Price - Low to High"]')
selected_sorting_loc = (By.XPATH, '//*[@class="d-none d-lg-inline"]')
list_loc = (By.XPATH, '//*[@class="oi oi-view-list"]')
product_loc = (By.XPATH, '//*[text()="Desk Stand with Screen"]')
first_itemt = (By.CSS_SELECTOR, '.oe_currency_value:nth-child(1)')

