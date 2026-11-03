import pytest


@pytest.mark.cart
def test_tel_is_displayed(cart_page):
    cart_page.open_page()
    cart_page.verify_text_display_tel_loc_is('+1 555-555-5556')


@pytest.mark.cart
def test_text_button_sing_in(cart_page):
    cart_page.open_page()
    cart_page.verify_text_display_button_sign_in('Sign in')


@pytest.mark.cart
def test_button_sing_in_is_displayed(cart_page):
    cart_page.open_page()
    cart_page.verify_text_display_button_sign_in('Sign in')


@pytest.mark.cart
def test_authorization(cart_page):
    cart_page.open_page()
    cart_page.going_to_authorization_in_new_tab()
    cart_page.fill_login_form('qwerty@mail.ru', 'qwerty')
    cart_page.verify_text_alert('Wrong login/password')

