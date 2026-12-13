import pytest
import requests
from selenium import webdriver
from data import Urls
from helpers import generate_user_data


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()

    browser.maximize_window()
    browser.get(Urls.MAIN)

    yield browser

    browser.quit()

@pytest.fixture
def created_user():
    payload = generate_user_data()
    response = requests.post(Urls.API_REG, json=payload)
    access_token = response.json().get('accessToken')

    yield payload

    if access_token:
        requests.delete(Urls.API_USER, headers={'Authorization': access_token})
 