import time
import csv
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
URL = 'https://2gis.ru/moscow/search/Грузчики'
TARGET_COUNT = 20
def parse_2gis_mobile():
    print("Запускаю невидимый мобильный браузер...")
    options = webdriver.ChromeOptions()
    mobile_emulation = {
        "deviceMetrics": {"width": 393, "height": 852, "pixelRatio": 3.0},
        "userAgent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
}
    options.add_experimental_option("mobileEmulation", mobile_emulation)
    options.add_argument('--disable-blink-features=AutomationControlled')
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.get(URL)
    print("Жду загрузки страницы...")
    time.sleep(5)
    companies = []
    seen_names = set()
    page = 1
    try:
        while len(companies) < TARGET_COUNT:
            print(f"Собираю страницу {page}...")
            cards = driver.find_elements(By.XPATH, "//a[contains(@href, '/firm/')]")
            if not cards:
                print("Карточки не найдены. Возможно, 2ГИС нас вычислил.")
                break
            for card in cards:
                if len(companies) >= TARGET_COUNT:
                    break
                try:
                    name = card.text.strip()
                    if not name or name in seen_names:
                        continue
                    site_link = card.find_elements(By.XPATH,
                                                   ".//a[contains(@href, 'http') and not(contains(@href, '2gis'))]")
                    if not site_link:
                        companies.append([name, "Нет сайта"])
                        seen_names.add(name)
                        print(f"[{len(companies)}] Найдено: {name}")
                except:
                    pass
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(random.uniform(2, 4))
            page += 1
            if page > 10 and len(companies) == 0:
                print("Долго ищем, ничего нет. Останавливаюсь.")
                break
    except Exception as e:
        print(f"Ошибка: {e}")
    finally:
        driver.quit()
    if companies:
        with open('companies_2gis.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerow(['Название компании', 'Сайт'])
            writer.writerows(companies)
        print(f"УРА! Собрано {len(companies)} компаний. Файл сохранен!")
    else:
        print("Ничего не собрали. 2ГИС нас победил.")
if __name__ == "__main__":
    parse_2gis_mobile()