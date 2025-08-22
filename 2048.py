#2048

import time

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

browser = webdriver.Firefox()

browser.get('https://play2048.co/')

#Press to accept recomended cookies
try:
    #Wait at least 8 seconds for element to appear
    accept_cookies = WebDriverWait(browser, 8).until(
        EC.presence_of_element_located((By.CSS_SELECTOR,\
        "#ez-accept-all"))
    )
    
    time.sleep(0.5) #crapa daca nu are print inainte

    accept_cookies.click()
except Exception:
    raise Exception

#Send up,right,down and left keys to site 50 times
iteration = 0

while iteration < 50:
    action = ActionChains(browser)
    action.send_keys(Keys.ARROW_UP)
    action.send_keys(Keys.ARROW_RIGHT)
    action.send_keys(Keys.ARROW_DOWN)
    action.send_keys(Keys.ARROW_LEFT)
    action.perform()
    iteration += 1
