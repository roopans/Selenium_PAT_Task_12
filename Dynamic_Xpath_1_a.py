import threading
from operator import contains
from threading import Thread

import pytest_html
import selenium
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

siteUrl = 'https://www.guvi.in/'

# automation with chrome browser
driver = webdriver.Chrome()
# Get site url for assertion
driver.get(siteUrl)
driver.maximize_window()
# login the application
def test_validate_hrefelement():
    if driver.find_element(By.XPATH, "(//div/a[@href='/zen-class/ai-software-development-course/'])//parent::div/a").is_enabled():
        print("href parent element is enabled")
    else:
        print("href parent element is not enabled")
    time.sleep(3)