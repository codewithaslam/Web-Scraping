import requests
from bs4 import BeautifulSoup
import pandas as pd 

##WORK 1

# URL = "https://www.scrapethissite.com/pages/simple/"
# res = requests.get(URL)

# if(res.status_code==200):
#     with open("scarped_data/data1.html","w",encoding="utf-8") as f:
#         f.write(res.text)
#     print("Page Saved Successfully!!")
# else:
#     print("Failed to Fetch page!!")

##WORK 2

pg_count = 1
while True:
    URL = f"https://quotes.toscrape.com/page/{pg_count}/"
    res = requests.get(URL)
    
    soup=BeautifulSoup(res.text,"lxml")
    quotes = soup.select("div.quote")
    
    if not quotes:
        print("No valid Pages Anymore!!")
        break
    with open(f"scarped_data/quotes{pg_count}.html","w",encoding="utf-8") as f:
        f.write(res.text)
        print(f"Successfully Downloaded the Page{pg_count}!!")
    pg_count += 1
    