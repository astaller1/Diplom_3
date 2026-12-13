import allure
from data import Urls
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.suite('Основная функциональность')
class TestMainFunctionality:
    @allure.title('Переход по клику на "Конструктор"')
    def test_constructor_click_leads_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(Urls.LOGIN)
        main_page.click_constructor_button()

        assert main_page.check_constructor_title_displayed()

    @allure.title('Переход по клику на раздел "Лента заказов"')
    def test_click_order_feed_leads_to_feed(self, driver):
        main_page = MainPage(driver)
        feed_page = OrderFeedPage(driver)
        main_page.open_url(Urls.MAIN)
        main_page.click_order_feed_button()

        assert feed_page.is_feed_title_visible()

    @allure.title('Клик по ингредиенту открывает всплывающее окно с деталями')
    def test_ing_click_shows_ing_details(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ing()

        assert main_page.check_ing_modal_visible()

    @allure.title('Всплывающее окно с деталями ингредиентов закрывается кликом по крестику')
    def test_ing_details_close_w_close_button(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ing()
        main_page.close_modal()

        assert main_page.check_ing_details_closed()

    @allure.title('Счетчик ингредиента увеличивается при добавлении в заказ')
    def test_ing_number_increases_when_added(self, driver):
        main_page = MainPage(driver)
        before = main_page.get_ing_counter_number()
        main_page.add_ing_to_order()
        after = main_page.get_ing_counter_number()

        assert before < after
 