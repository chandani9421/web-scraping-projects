import requests
import pandas as pd
from bs4 import BeautifulSoup

quotelist = []

website_url = "https://quotes.toscrape.com/"
url = website_url


while True:
    r = requests.get(url)
    soup = BeautifulSoup(r.content, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for items in quotes:
        # finding books title
        title_tags = items.find("span", class_= "text")
        title = title_tags.text.strip()
        # finding author
        author_tag = items.find("small", class_="author")
        author = author_tag.text.strip()
        # finding link
        link = website_url + items.find("a")["href"]
        # finding tags
        tags = [tag.text for tag in items.find_all("a", class_="tag")]

        # storing data in dictionary
        quote_data = {
            "Quotes": title,
            "Author": author,
            "Link": link,
            "tag" : tags
        }
        quotelist.append(quote_data)

    # finding the next_page
    next_button = soup.find("li", class_ ="next")
    # next page url should be quall to website url +next page
    if next_button:
        next_page = next_button.find("a")["href"]
        url = website_url + next_page
    else:
        break   #no next page
# saving data





