import requests
from bs4 import BeautifulSoup

url = "https://news.ycombinator.com/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all("span", class_="titleline")

    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, item in enumerate(headlines, 1):
            title = item.text.strip()
            file.write(f"{i}. {title}\n")

    print("Headlines saved to headlines.txt")
else:
    print("Failed to fetch the website. Status code:", response.status_code)