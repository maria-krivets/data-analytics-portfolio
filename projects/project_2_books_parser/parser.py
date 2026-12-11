import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"

import requests
from lxml import html
import pandas as pd
import time

# Базовый URL для пагинации (обрати внимание на {} для номера страницы)
base_url = "http://books.toscrape.com/catalogue/page-{}.html"

data = []
total_pages = 50  # Мы знаем, что там 50 страниц

print("Начинаем сбор данных...")

for page in range(1, total_pages + 1):
    url = base_url.format(page)
    response = requests.get(url)
    tree = html.fromstring(response.text)
    
    books = tree.xpath('//article[contains(@class, "product_pod")]')
    
    for book in books:
        title = book.xpath('.//h3/a/@title')[0]
        price = book.xpath('.//p[contains(@class, "price_color")]/text()')[0]
        rating = book.xpath('.//p[contains(@class, "star-rating")]/@class')[0].split()[1]
        
        data.append({'title': title, 'price': price, 'rating': rating})
    
    # Небольшая пауза, чтобы не заблокировали (0.1 секунды)
    time.sleep(0.1) 
    
    if page % 10 == 0:
        print(f"Собрано страниц: {page} из {total_pages}")

# Сохраняем в новый файл
df = pd.DataFrame(data)
df.to_csv('books_all.csv', index=False)

print(f"Готово! Собрано {len(data)} книг. Файл books_all.csv создан.")