from pages.login_page import LoginPage

VALID_EMAIL = "manuel@gmail.com"
VALID_PASSWORD = "Manuel12345$"

def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    assert login_page.is_logged_in() is True

