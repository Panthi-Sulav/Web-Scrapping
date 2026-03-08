import requests
from bs4 import BeautifulSoup
import json

# url = "https://english.onlinekhabar.com/three-day-public-holiday-for-election.html"
# url = "https://english.onlinekhabar.com/holi-colours-and-skin-health-risks-and-precautions.html"
# url = "https://thehimalayantimes.com/nepal-votes/action-will-be-taken-against-online-platforms-that-conduct-live-polls"
# url = "https://kathmandupost.com/cricket/2026/02/27/army-and-police-in-consecutive-finals-of-jay-trophy"
# url = "https://english.onlinekhabar.com/election-commission-decides-to-allow-domestic-and-international-flights-on-election-day.html"
url = "https://thehimalayantimes.com/nepal/alcohol-sale-consumption-banned-until-final-hor-poll-results"

response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "html.parser")

title = soup.find("title").get_text(strip=True) # Note: strip=True helps clean up weird symbols and extra spaces

paragraphs = soup.find_all("p")
content = " ".join([p.get_text() for p in paragraphs])

data = {
    "title": title,
    "content": content
}

with open("scrape.jsonl", "a") as f:
    f.write(json.dumps(data) + "\n")

# print(data)
print("Data saved")