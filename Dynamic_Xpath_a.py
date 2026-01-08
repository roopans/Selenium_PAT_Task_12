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
def test_validateparentxpath_LiveClasses():
    if driver.find_element(By.XPATH, "(//div[@id='solutions']//descendant::p[text()='LIVE Classes'])[1]").is_enabled():
        print("Live Classes is enabled")
    else:
        print("Live Classes is not enabled")
    time.sleep(3)

def test_validateparentxpath_Courses():
    if driver.find_element(By.XPATH, "(//div[@id='solutions']//descendant::p[text()='Courses'])[1]").is_enabled():
        print("Courses is enabled")
    else:
        print("Courses is not enabled")
    time.sleep(3)

def test_validateparentxpath_Practice():
    if driver.find_element(By.XPATH, "(//div[@id='solutions']//descendant::p[text()='Practice'])[1]").is_enabled():
        print("Practice is enabled")
    else:
        print("Practice is not enabled")
    time.sleep(3)

def test_validateparentxpath_Resources():
    if driver.find_element(By.XPATH, "(//div[@id='solutions']//descendant::p[text()='Resources'])[1]").is_enabled():
        print("Resources is enabled")
    else:
        print("Resources is not enabled")
    time.sleep(3)

def test_validateparentxpath_Our_Products():
    if driver.find_element(By.XPATH, "(//div[@id='solutions']//descendant::p[text()='Our Products'])[1]").is_enabled():
        print("Our Products is enabled")
    else:
        print("Our Products is not enabled")
    time.sleep(3)

