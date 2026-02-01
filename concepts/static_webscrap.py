import requests
from  bs4 import BeautifulSoup

url="https://hscresult.mkcl.org/"

response= requests.get(url)

data=BeautifulSoup(response.text,"html.parser")

for link in data.find_all("a"):
    print(link.get("href"))
