import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime


class Scraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.base_url = "https://mrvintage.pl"

    def scrape_articles(self, pagenumber):

        url = f"{self.base_url}/page/{pagenumber}"

        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status() # sprawdza czy nie bylo bledu
            soup = BeautifulSoup(response.content, 'html.parser') # parsowanie html
            # wybieranie elementu z selektorem CSS
            # element = soup.select_one("#__next > div.PageGroup_page__vV0v1 > div:nth-child(4) > div.PageGroup_right__CvO1K > section:nth-child(2) > div > article:nth-child(2) > a > h3")
            # element = soup.select('div') # wszystkie divy
            element = soup.find_all('article')
        except:
            print("Błąd podczas pobierania strony.")
        else:
            articles = []
            for i in range(len(element)):

                    comments = element[i].find('a', class_='comments')
                    if comments is not None:
                        title=(element[i].find("a").__getitem__("title"))
                        number_of_comments = int(comments.text)
                        to_append = (title, number_of_comments)
                        articles.append(to_append)
                        # print(to_append)
            # print(soup.prettify()) # wdrukuje calego htmla ladnie
        return articles

# Test scraper
if __name__ == "__main__":
    scraper = Scraper()
    for i in range (1, 10):
        # print(f'--- Strona {i} ---')
        articles = scraper.scrape_articles(i)
