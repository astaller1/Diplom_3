from selenium.webdriver.common.by import By

class OrderFeedLocators:
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_ORDERS_NUMBER =  (By.XPATH, "//p[text()='Выполнено за все время:']/../p[2]")
    TODAY_ORDERS_NUMBER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/../p[2]")
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]")
 