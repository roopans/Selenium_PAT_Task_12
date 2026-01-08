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
def test_validateparentxpath_LiveClasses_second_child():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[1]/following-sibling::div/div[2]/div/img)[2]").is_enabled():
        print("second child element is enabled")
    else:
        print("second child element is not enabled")
    time.sleep(3)

def test_validateparentxpath_Courses_second_Child():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[2]/following-sibling::div/div[2]/div/img)[2]").is_enabled():
        print("second child element is enabled")
    else:
        print("second child element is not enabled")
    time.sleep(3)