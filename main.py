import bs4
import requests
from datetime import datetime

KEYWORDS = ['дизайн', 'фото', 'web', 'python', 'API', 'kotlin', 'nanoCAD']
URL = 'https://habr.com/ru/articles/'

response = requests.get(URL)
response.raise_for_status()

soup = bs4.BeautifulSoup(response.text, features='lxml')
articles = soup.find_all('article')

for article in articles:
    title_element = article.find('h2')
    if not title_element:
        continue

    title = title_element.text.strip()
    title_link = title_element.find('a')['href']
    link = f"https://habr.com{title_link}"

    time_element = article.find('time')
    if time_element:
        datetime = time_element['title']
    else:
        datetime = 'N/A'

    preview = article.find('div', class_='article-formatted-body').text\
        if article.find('div', class_='article-formatted-body') else ''
    if any(keyword.lower() in (title + preview).lower() for keyword in KEYWORDS):
        print(f"{datetime} | {title} | {link}")

