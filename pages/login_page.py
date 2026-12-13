import allure
from data import Urls
from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step('Авторизация')
    def login(self, email, password):
        self.open_url(Urls.LOGIN)
        self.send_keys_element(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys_element(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)
        self.find_element(MainPageLocators.PLACE_ORDER_BUTTON)
 