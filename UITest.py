from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service  # 新增Service类
from selenium.webdriver.chrome.options import Options  # 如需配置浏览器选项时使用
import time
chrome_service = Service(executable_path=r'C:\Users\CuiYu\PycharmProjects\PythonProject1\.venv\Lib\site-packages\chromedriver_py\chromedriver_win64.exe')
driver = webdriver.Chrome(service=chrome_service)
driver.get("https://www.baidu.com")
time.sleep(10)
t = driver.find_element(By.CSS_SELECTOR, '#')
print(t)
#pic = driver.get_screenshot_as_png()
#with open("baidu.png", "wb") as fp:
    #fp.write(pic)
#driver.close()
#test1 = driver.find_element_by_id('s_is_result_css')
#print(test1)
