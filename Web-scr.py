
from selenium.common import TimeoutException
from selenium.webdriver import Chrome, Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

def wait_element(browser, delay=3, by=By.CSS_SELECTOR, value = None):
    try:
        return WebDriverWait(browser, delay).until(expected_conditions.presence_of_element_located((by, value)))
    except TimeoutException:
        return None


chrome_path = ChromeDriverManager().install()
service = Service(executable_path=chrome_path)
browser = Chrome(service=service)

browser.get("https://habr.com/ru/articles/")

articles_list = browser.find_elements(by=By.CSS_SELECTOR,value='article.tm-articles-list__item')

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
links = []
for article in articles_list:
    preview_text = article.text.lower()

    if any(word in preview_text for word in KEYWORDS):
        link = wait_element(article, value='a').get_attribute('href')
        title = wait_element(article, value = 'h2').text
        date = ' '.join(wait_element(article, value = 'time').get_attribute('datetime').rstrip('000Z').split('T'))
        print(f'{date} {title} {link}')
