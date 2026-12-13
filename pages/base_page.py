import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    @allure.step('Открыть страницу')
    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(expected_conditions.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait.until(expected_conditions.element_to_be_clickable(locator))
        ActionChains(self.driver).move_to_element(element).click().perform()

    def send_keys_element(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)

    def get_elements_text(self, locator):
        return self.find_element(locator).text

    def is_element_visible(self, locator):
        return self.find_element(locator).is_displayed()

    def wait_for_invisibility(self, locator):
        return self.wait.until(expected_conditions.invisibility_of_element_located(locator))

    def drag_and_drop_element(self, start_locator, finish_locator):
        start = self.find_element(start_locator)
        finish = self.find_element(finish_locator)
        drag_and_drop(self.driver, start, finish)
 