import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    'host': '157.180.33.100',
    'port': '5432',
    'dbname': 'google_maps_crm_db',
    'user': 'postgres',
    'password': 'godofwar@228555'
}

def fetch_data(query) -> dict:
    """ Универсальная функция для выполнения SQL-запросов. """
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Exception as e:
        print(f"Ошибка при подключении к базе данных: {e}")
        return []

def fetch_all_cities() -> RealDictCursor:
    return fetch_data("SELECT * FROM public.main_app_city ORDER BY id ASC")

def fetch_all_states() -> RealDictCursor:
    return fetch_data("SELECT * FROM public.main_app_state ORDER BY id ASC")

def fetch_all_countries() -> RealDictCursor:
    return fetch_data("SELECT * FROM public.main_app_country ORDER BY id ASC")

def fetch_all_categories() -> RealDictCursor:
    return fetch_data("SELECT * FROM public.main_app_category ORDER BY id ASC")