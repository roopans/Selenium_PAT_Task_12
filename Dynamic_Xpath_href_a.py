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
def test_validatexpath_acestor():
    acestor = driver.find_element(By.XPATH, "//div/ancestor::*")
    print(acestor.text)

def test_validatexpath_followingsibling():
    followingsibling = driver.find_element(By.XPATH, "//div/following-sibling::div")
    print(followingsibling.text)

def test_validatexpath_preceding():
    preceding = driver.find_element(By.XPATH, "//div/preceding::div")
    print(preceding.text)

