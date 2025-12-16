from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager    
from selenium.webdriver.chrome.options import Options
options=Options()
options.add_experimental_option("detach",True)
url="https://www.amazon.in/s?k=phone"
driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=options)
driver.get(url)