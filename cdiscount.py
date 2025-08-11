from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import pandas as pd

options = Options()
options.headless = True
driver = webdriver.Chrome(options=options)

url = "https://fr.banggood.com/Wholesale-Electric-Scooter-ca-6010.html?bid=2107020101&from=nav"
driver.get(url)

# Attendre que les produits soient chargés (max 10 sec)
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.p-wrap"))
)

html = driver.page_source
driver.quit()

soup = BeautifulSoup(html, 'html.parser')

products = soup.find_all('div', class_='p-wrap')

titles = []
prices = []
discounts = []

for product in products:
    title_tag = product.find('a', class_='title')
    price_tag = product.find('span', class_='price')
    discount_tag = product.find('span', class_='price-discount')

    titles.append(title_tag.text.strip() if title_tag else None)
    prices.append(price_tag.text.strip() if price_tag else None)
    discounts.append(discount_tag.text.strip() if discount_tag else None)

df = pd.DataFrame({
    "Titre": titles,
    "Prix": prices,
    "Remise": discounts
})

print(df)
df.to_csv("banggood_trottinettes.csv", index=False, encoding="utf-8-sig")
