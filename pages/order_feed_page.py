import allure
from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions


class OrderFeedPage(BasePage):
    @allure.step('Проверить, что открыт заголовок "Лента заказов"')
    def is_feed_title_visible(self):
        return self.is_element_visible(OrderFeedLocators.FEED_TITLE)

    @allure.step('Получить число из счетчика "Выполнено за все время"')
    def get_total_orders_number(self):
        return int(self.get_elements_text(OrderFeedLocators.TOTAL_ORDERS_NUMBER))

    @allure.step('Получить число из счетчика "Выполнено за сегодня"')
    def get_today_orders_number(self):
        return int(self.get_elements_text(OrderFeedLocators.TODAY_ORDERS_NUMBER))

    @allure.step('Проверить, что заказ {order_number} появляется в разделе "В работе"')
    def check_order_number_in_progress(self, order_number):
        return self.wait.until(expected_conditions.text_to_be_present_in_element(OrderFeedLocators.ORDERS_IN_PROGRESS, order_number))
 