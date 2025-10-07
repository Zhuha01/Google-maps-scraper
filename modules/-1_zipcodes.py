import csv
from load_django import *
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'google_maps_project')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from CONFIG import ZIP_TABLE, CATEGORY_OF_REQUEST, COUNTRY

PATH_TO_POSTCODE_FILE = os.path.join(os.getcwd(), '..', 'files/us_zipcodes.csv')


with open(PATH_TO_POSTCODE_FILE, 'r') as ff:
    reader = csv.reader(ff)
    next(reader)

    for num, row in enumerate(reader, 1):
        print(num)
        ZIP_Code,City,State,Latitude,Longitude = row # Строка с кодом почтового индекса, название города, название штата

        obj, created = ZIP_TABLE.objects.get_or_create( # Создание объекта Zip и сохранение его в базу данных
            zip_code=ZIP_Code.strip(), # Код
            category = CATEGORY_OF_REQUEST, # Запрос для поиска
            country = COUNTRY, # Страна
            state = State.strip(), # Штат
            city = City.strip(), # Город
        )
        print(created, obj)

items = ZIP_TABLE.objects.all()
print(len(items))
