from load_django import *
from CONFIG import ZIP_TABLE, KEYWORD_TABLE

for data in ZIP_TABLE.objects.order_by('id').filter(status='New'):
    category = data.category
    country = data.country
    state = data.state
    city = data.city
    zip_code = data.zip_code

    # Формирование ссылки для запроса который будет введён в поле поиска гугл карт
    link = f'https://www.google.com.ua/maps/search/{country}+{city}+{zip_code}+{category}/?hl=en'
    
    obj, created = KEYWORD_TABLE.objects.get_or_create(
        country = country,
        state = state,
        city = city,
        zip_code = zip_code,

        category = category,
        link = link,
    )
    data.status = 'Done'
    data.save()
    print(created, obj, obj.state, obj.zip_code, obj.city)