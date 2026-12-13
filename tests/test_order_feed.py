import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from data import Urls


@allure.suite('Раздел "Лента заказов"')
class TestOrderFeed:
    @allure.title('При создании нового заказа счетчик "Выполнено за все время" увеличивается')
    def test_order_feed_total_numb_inc_after_order(self, driver, created_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        login_page.login(created_user['email'], created_user['password'])
        main_page.click_order_feed_button()
        before = feed_page.get_total_orders_number()

        main_page.click_constructor_button()
        main_page.create_order_get_number()
        main_page.click_order_feed_button()
        after = feed_page.get_total_orders_number()

        assert before < after

    @allure.title('При создании нового заказа счетчик "Выполнено за сегодня" увеличивается')
    def test_order_feed_today_numb_inc_after_order(self, driver, created_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        login_page.login(created_user['email'], created_user['password'])
        main_page.click_order_feed_button()
        before = feed_page.get_today_orders_number()

        main_page.click_constructor_button()
        main_page.create_order_get_number()
        main_page.click_order_feed_button()
        after = feed_page.get_today_orders_number()

        assert before < after

    @allure.title('Номер оформленного заказа появляется в разделе "В работе"')
    def test_order_number_appears_in_progress(self, driver, created_user):
        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)

        login_page.login(created_user['email'], created_user['password'])
        order_number = main_page.create_order_get_number(close=False)
        feed_page.open_url(Urls.FEED)

        assert feed_page.check_order_number_in_progress(order_number)
 