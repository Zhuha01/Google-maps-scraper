from load_django import *
from parser_app.models import Place, Review

from additional.selenium_launcher import SeleniumDriver
from additional.review import ReviewCollector

driver = SeleniumDriver()
scraper = ReviewCollector(driver.get_driver())

for place_item in Place.objects.filter(status_review='New').order_by('id'):
    print("-"*50)
    try:
        driver.load_url(place_item.link) # Загрузка ссылки для работы в драйвер
        print(f'Url - {place_item.link}')

        reviews_list_main = scraper.collect_reviews() # Сбор списка отзывов заведения
        if reviews_list_main:
            for item_review in reviews_list_main:
                obj, cretaed = Review.objects.get_or_create(
                    # User information
                    author = item_review.get('Author'),

                    # Review information
                    info = item_review.get('Info'),
                    date = item_review.get('Date'),
                    likes = item_review.get('Likes'),
                    text = item_review.get('Review'),
                    rating = item_review.get('Rating'),

                    company_name = place_item.name,
                    company_link = place_item.link,

                    images = item_review.get('Images'),
                )

            place_item.status_review = "Done"
            place_item.save()
        
        else:
            print("reviews_list IS EMPTY")
            place_item.status_review = "Empty"
            place_item.save()

    except Exception as e:
        print("LOADERROR")
        print(e)
        place_item.status_review = "LoadError"
        place_item.save()
        continue
    print("-"*50)

scraper.close()