import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions


class MainPage(BasePage):
    @allure.step('Нажать на кнопку "Конструктор" в шапке')
    def click_constructor_button(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нажать на кнопку "Лента заказов" в шапке')
    def click_order_feed_button(self):
        self.click_element(MainPageLocators.ORDER_FEED)

    @allure.step('Проверить, что открыт заголовок "Соберите бургер"')
    def check_constructor_title_displayed(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.step('Кликнуть на первый ингредиент')
    def click_first_ing(self):
        self.click_element(MainPageLocators.FIRST_INGREDIENT)

    @allure.step('Проверить, что появилось окно "Детали ингредиентов"')
    def check_ing_modal_visible(self):
        return self.is_element_visible(MainPageLocators.MODAL_INGREDIENT_TITLE)

    @allure.step('Закрыть всплывающее окно кликом по крестику')
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.MODAL_OVERLAY)

    @allure.step('Проверить, что окно с деталями ингредиента закрылось')
    def check_ing_details_closed(self):
        return self.wait_for_invisibility(MainPageLocators.MODAL_INGREDIENT_TITLE)

    @allure.step('Перетащить ингредиент в конструктор бургера')
    def add_ing_to_order(self):
        self.drag_and_drop_element(
            MainPageLocators.FIRST_INGREDIENT,
            MainPageLocators.BASKET_DROP
        )

    @allure.step('Получить значение счетчика ингредиентов')
    def get_ing_counter_number(self):
        return int(self.get_elements_text(MainPageLocators.FIRST_INGREDIENT_NUMBER))

    @allure.step('Сделать заказ и получить его номер')
    def create_order_get_number(self, close=True):
        self.add_ing_to_order()
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)
        self.wait.until_not(expected_conditions.text_to_be_present_in_element(MainPageLocators.ORDER_NUMBER_IN_MODAL,'9999'))
        order_number = self.get_elements_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)
        if close:
            self.close_modal()
        return order_number
 