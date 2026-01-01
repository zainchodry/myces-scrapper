import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import random
import requests
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

data = {
    "badge":[],
    "title":[],
    "description":[],
    "previous_price":[],
    "current_price":[],
    "rating":[],
    "offer":[]
}

try:
    url = "https://www.macys.com/shop/mens/shop-all-mens-shoes/mens-boots?id=55637"
    print("Opening Myces Website....!")
    driver.get(url)
    time.sleep(random.uniform(1,7))

    soup = BeautifulSoup(driver.page_source, "html.parser")

    badges = soup.select("div.corner-badge-container")
    titles = soup.select("div.product-brand.heavy")
    descriptions = soup.select("h3.product-name h3-exp-style")
    previous_prices = soup.select("div.current-prev-value-labels.inline-value-badge")
    current_prices = soup.select("div.data-v-34991bb0")
    ratings = soup.select("span.rating-description")
    offers = soup.select("div.badge-container")

    for i in range (max(len(badges), len(titles), len(descriptions), len(previous_prices), len(current_prices), len(ratings), len(offers))):
        badge = badges[i].get_text(strip=True) if i < len(badges) else "N/A"
        title = titles[i].get_text(strip=True) if i < len(titles) else "N/A"
        description = descriptions[i].get_text(strip=True) if i < len(descriptions) else "N/A"
        previous_price = previous_prices[i].get_text(strip=True) if i < len(previous_prices) else "N/A"
        current_price = current_prices[i].get_text(strip=True) if i < len(current_prices) else "N/A"
        rating = ratings[i].get_text(strip=True) if i < len(ratings) else "N/A"
        offer = offers[i].get_text(strip=True) if i < len(offers) else "N/A"

        data["badge"].append(badge)
        data["title"].append(title)
        data["description"].append(description)
        data["previous_price"].append(previous_price)
        data["current_price"].append(current_price)
        data["rating"].append(rating)
        data["offer"].append(offer)

        print(f"Badge : {badge}")
        print(f"Title : {title}")
        print(f"Description: {description}")
        print(f"Previous-Price : {previous_price}")
        print(f"Current-Price: {current_price}")
        print(f"Rating: {rating}")
        print(f"Offer: {offer}")

    df = pd.DataFrame(data)
    df.to_csv("myces.csv", index=False)
    df.to_excel("mycev.xlsx", index = False)
    print("Data Were Saved Successfully in VSC and XLSX")

except Exception as e:
    print(f"An Exception Were Occured {e}")

finally:
    driver.quit()
    