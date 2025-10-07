import requests
import time
from load_django import *
from CONFIG import PLACE_TABLE

from additional.emails_by_popular import EmailExtractor
from additional.emails_mailto import MailtoEmailExtractor
from additional.emails_corpmail import CorpEmailExtractor
from additional.social import SocialLinksExtractor
from additional.email_domains import top_email_domains
from concurrent import futures

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Cookie": "LOGIN_INFO=AFmmF2swRQIhAPnQlOhsYgSuM9_TY4-RUbxy_zHG1VOocnEcqo9QMYpuAiBmr53RVz9SYLctC6-oeXc330mAxSNzi5Z9SuTmoOjV4Q:QUQ3MjNmei0yaXJFbkNUN0dBUGNDNklSTFVGVENSc1dyMXpDTlY3Z2F0bFE3blB4MkJXREU0azVOU18xRzhZZzB4eldXR2F1NlpwN3BrQVdFZ2xuNEQySVlhNzJRanRGWWlqTnNRZGIzUWl5NDNhdEZKYW5ZMGNMR1lPQm1IQmROUGRjSEZaalhTMFdla1FBN1prdTA1b2FScjJqRmg4NTVR"
}

# Инициализация экстрактора
email_extractor = EmailExtractor(top_email_domains)
social_extractor = SocialLinksExtractor(headers)

# Функция для повторной попытки загрузки страницы
def load_page_with_retries(url, retries=2, delay=3, timeout=10):
    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            print(f"Error: Could not load the page {url} ({e}). Attempt {attempt + 1} of {retries}.")
            if attempt < retries - 1:
                time.sleep(delay)
            else:
                return None

# Основной цикл обработки сайтов
def main(item: PLACE_TABLE):
    if not item.website:
        item.status = 'Done'
        item.save()
        # continue
        return
        
    print(f"\nProcessing {item.website}")

    response = load_page_with_retries(item.website)
    if response is None:
        item.status = 'LoadError'
        item.save()
        # continue
        return

    # Извлечение email-адресов
    emails = email_extractor.extract(response.text)
    
    if not emails:
        extractor = MailtoEmailExtractor(response.text)
        emails = extractor.find_emails()
    
    if not emails:
        extractor = CorpEmailExtractor(response.text)
        emails = extractor.find_corp_emails(item.website)
    
    if not emails:
        emails = None
    
    item.email = emails    
    print(f"Emails found: {emails}")

    # Извлечение социальных ссылок
    social_links = social_extractor.extract_links(item.website)
    
    item.instagram = social_links.get('instagram')
    item.facebook = social_links.get('facebook')
    item.twitter = social_links.get('twitter')
    item.linkedin = social_links.get('linkedin')
    item.youtube = social_links.get('youtube')

    # Обновление статуса
    item.status = 'Done'
    item.save()

    # Обновление статуса
    print(f"Social links found: {social_links}")

items = PLACE_TABLE.objects.filter(status='New').order_by('id') # Подключения многопотока для отработки

with futures.ThreadPoolExecutor(40) as executor:
    executor.map(main, items)