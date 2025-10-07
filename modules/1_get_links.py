from load_django import *
from CONFIG import KEYWORD_TABLE, LINK_TABLE

from additional.search_companies import GoogleMapsScraper

# Создаётся объект из файла search_companies для сбора ссылок на страницу отдельного заведения по запросу.
scraper = GoogleMapsScraper()

for item in KEYWORD_TABLE.objects.filter(status='New').order_by('id'):
    respone = scraper.scrape_link(item.link) # Вызов метода для получения ссылок по каждому заведению.
    count = 0 # Счётчик для количества добавленных ссылок

    for name, link in respone.items(): # Итерируемся по словарю где ключ - название заведения, а значение - ссылкаю.
        obj, created = LINK_TABLE.objects.get_or_create(
            link=link,
            defaults={
                'country': item.country,
                'city': item.city,
                'state': item.state,
                'zip_code': item.zip_code,
                'category': item.category,
                'name': name,
            }
        )
        print(created, obj)
        if created: count+=1

    print(f"Add {count} new links from {len(respone)} links")
    item.status = 'Done'
    item.save()