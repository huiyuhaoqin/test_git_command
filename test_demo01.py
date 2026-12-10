from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import pytest


class TestCase():
    def setup_method(self):
        chrome_service = Service(executable_path=r'C:\Users\CuiYu\PycharmProjects\PythonProject1\.venv\Lib\site-packages\chromedriver_py\chromedriver_win64.exe')
        self.driver = webdriver.Chrome(service=chrome_service)
    def teardown_method(self):
        self.driver.quit()
    def test_case01(self):
        self.driver.get("https://www.baidu.com")
        self.driver.find_element(By.ID, 'kw').send_keys('Python')
        self.driver.find_element(By.ID, 'su').click()
    def test_case02(self):
        self.driver.get("https://www.baidu.com")
        self.driver.find_element(By.ID, 'kw').send_keys('Java')
        self.driver.find_element(By.ID, 'su').click()
    def test_case03(self):
        self.driver.get("https://www.baidu.com")
        self.driver.find_element(By.ID, 'kw').send_keys('go')
        self.driver.find_element(By.ID, 'su').click()
