from selenium import webdriver
import pytest
from pages.cart_page import CartPage
from pages.product_page import ProductPage
from pages.shop_page import ShopPage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture()
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture()
def product_page(driver):
    return ProductPage(driver)


@pytest.fixture()
def shop_page(driver):
    return ShopPage(driver)
