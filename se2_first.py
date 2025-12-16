from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager    
from selenium.webdriver.chrome.options import Options
import time


options=Options()
options.add_experimental_option("detach",True)

url="https://www.amazon.in/s?k=phone"
driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=options)
driver.get(url)
driver.execute_script("window.scrollTo(0, doucument.body.scrollHeight);")
time.sleep(3)
selectors="h2.a.size-medium.a-scraping-none span"

wait= webdriver(driver, 30)

wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR,selectors)))
titles = driver.find_elements(By.CSS_SELECTOR, selectors)
if titles:
    print("First title:", titles[0].text)
else:
    print("No titles found.")

