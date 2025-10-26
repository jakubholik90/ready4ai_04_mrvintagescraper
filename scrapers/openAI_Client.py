from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from mrvintage_scraper import Scraper

scraper = Scraper()
articles_list=scraper.scrape_articles(1)
lines_string = ""
#print("--- Artykuly z MrVintage ---")
for i in range (len(articles_list)):
    lines_string += articles_list[i][0]+", "
    #print(articles_list[i])

load_dotenv()
client = OpenAI()

class CategorizedArticle(BaseModel):
    title: str
    category: str
    number_of_comments: str

class CategorizedArticleList(BaseModel):
    list : list[CategorizedArticle]


categories = ["sport", "fashion brand", "wydarzenia", "materialy krawieckie", "porady", "historia mody", "aktualne trendy"]

prompt = f"""
Skategoryzuj poniższe artykuły modowe do jednej z podanych kategorii.

Kategorie: {categories}

Zasady:
- Kategoryzuj TYLKO na podstawie tytułu. Jezeli tytul zawiera nazwiska osob lub nazwy marek, wydarzen, sprawdz w internecie aby upewnic sie do jakiej kategorii przypisac artykul.
- Użyj kategorii "inne" dla artykułów nie pasujących do innych kategorii
- Tytuły są po polsku
- MUSISZ zachować dokładną liczbę komentarzy z inputu dla każdego artykułu

Artykuły do kategoryzacji:
{articles_list}

Zwróć listę wszystkich artykułów z przypisanymi kategoriami i DOKŁADNIE tą samą liczbą komentarzy.
"""

response = client.responses.parse( #chat completions API
    model="gpt-4o-mini",
    input=prompt,
    text_format=CategorizedArticleList,
)

articles = response.output_parsed

for article in articles.list:
    print("-")
    print(article.title)
    print(article.category)
    print(article.number_of_comments)

if __name__ == "__main__":
    pass

categories_extended = {}
for i in range (0, len(categories)):
    category = categories[i]
    temporary_list =[]
    for article in articles.list:
        if article.category == category:
            temporary_list.append(article)
    categories_extended[category] = temporary_list
    print("---" + category + "---")
    print(categories_extended[category])


