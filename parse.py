from bs4 import BeautifulSoup
import pandas as pd

##WORK 1

# with open("scarped_data/data1.html","r") as f:
#     html_content = f.read()
    
# soup=BeautifulSoup(html_content,"lxml")
# all_h3=soup.find_all("h3")

# details = []

# for h3 in all_h3:
#     country=h3.get_text(strip=True)             #gets country name from the scarped_data using web.pg
    
#     # population=h3.find_next("div").select("span.country-population")[0].get_text(strip=True)  #below method also give same o/p
#     population=h3.find_next("div").select_one("span.country-population").get_text(strip=True)
    
#     details.append([country,population])
# df = pd.DataFrame(details,columns=["Country","Population"])
# df.to_csv("cleaned_data/data1.csv",index=False)
# print("Data is Cleaned and Stored as CSV file!!") 


##WORK 2
pg_count = 1
while True:
    try:
        with open(f"scarped_data/quotes{pg_count}.html","r",encoding="utf-8") as f:       
            pg_count +=1
    except:
        break
    
        
print("Number of Pages :",pg_count-1) 
details = []       
for i in range(1,pg_count):
    with open(f"scarped_data/quotes{i}.html","r",encoding="utf-8") as f:
        html_content=f.read()
    soup=BeautifulSoup(html_content,"lxml")
    all_quotes=soup.select("div.quote")
    
    for q in all_quotes:
        for t in q.select(".tags .tag"):
            if(t.get_text() == "life"):
                text = q.select_one("span.text").get_text()
                author = q.select_one("span small.author").get_text()
                details.append([text,author])
                df = pd.DataFrame(details,columns=["Quote","Author"])  
                
df.to_csv("cleaned_data/quotes.csv",index=False)  
print("Data is Cleaned and Stored as CSV file!!")  
                    
    