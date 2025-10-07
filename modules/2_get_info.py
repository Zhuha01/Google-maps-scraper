import re, json
from urllib.parse import urlparse

from load_django import *
from CONFIG import LINK_TABLE, PLACE_TABLE

from additional.selenium_launcher import SeleniumDriver

from additional.company_info import GoogleMapsScraper
from additional.about import AboutCollector

# Инициализация обычного драйвера селениум.
driver = SeleniumDriver()

# Инициализация объекта для сбора основной страницы заведения по ссылке.
scraper = GoogleMapsScraper(driver.get_driver())

# Инициализация объекта для сбора страницы About заведения по ссылке.
about_collector = AboutCollector(driver.get_driver())

pattern = r"!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)"

try:
    for item in LINK_TABLE.objects.filter(status='New').order_by('id'):
        print('\n'+item.link)

        driver.load_url(item.link) # Загрузка ссылки для работы в драйвер
        overview = scraper.get_overview() # Сбор основной страницы заведения
        about_info = about_collector.collect_about() # Сбор About страницы заведения

        match = re.search(pattern, item.link) # Поиск долготы и широты в ссылке
        if match:
            latitude = float(match.group(1))
            longitude = float(match.group(2))

        # Распаршиваем все значения из словаря overview
        obj, created = PLACE_TABLE.objects.get_or_create(
            link = item.link,
            defaults = {
                'category': item.category,
                'name': overview.get('name'),
                'rating': overview.get('rating'),
                'num_reviews': overview.get('num_reviews'),
                'about': about_info,
                'full_address': overview.get('full_address'),
                'country': overview.get('country'),
                'city': overview.get('city'),
                'state': overview.get('state'),
                'zip_code': overview.get('zip_code'),
                'address': overview.get('address'),
                'located_in': overview.get('located_in'),
                'lat': latitude,
                'lng': longitude,
                'place_type': overview.get('place_type'),
                'open_hours': overview.get('open_hours'),
                'open_24_7': overview.get('open_24_7'),
                'phone': overview.get('phone'),
                'website': overview.get('website') if overview.get('website') else None,
                'clear_website': urlparse(overview.get('website')).netloc if overview.get('website') else None,
            }
        )
        print(created, obj)
        
        item.status = 'Done'
        item.save()
            
finally:
    driver.quit()