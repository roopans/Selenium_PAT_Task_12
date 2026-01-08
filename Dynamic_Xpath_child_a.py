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
def test_validatechild_LiveClasses():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[1]/following-sibling::div/div[2]/div/img)[1]").is_enabled():
        print("child element is enabled")
    else:
        print("child element is not enabled")
    time.sleep(3)

def test_validatechild_Courses():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[2]/following-sibling::div/div[2]/div/img)[1]").is_enabled():
        print("child element is enabled")
    else:
        print("child element is not enabled")
    time.sleep(3)

def test_validatechildxpath_Practice():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[3]/following-sibling::div/div[2]/div/img)[1]").is_enabled():
        print("child element is enabled")
    else:
        print("child element is not enabled")
    time.sleep(3)

def test_validatechildxpath_Resources():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[4]/following-sibling::div/div[2]/div/img)[1]").is_enabled():
        print("child element is enabled")
    else:
        print("child element is not enabled")
    time.sleep(3)

def test_validatechildxpath_Our_Products():
    if driver.find_element(By.XPATH, "((//div[@id='solutions'])[5]/following-sibling::div/div[2]/div/img)[1]").is_enabled():
        print("child element is enabled")
    else:
        print("child element is not enabled")
    time.sleep(3)

