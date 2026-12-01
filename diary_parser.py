import requests
import json
import csv
BASE_URL = "https://one.43edu.ru"
API_URL = BASE_URL + ""
COOKIES_STR = ""
HEADERS = {
    "Accept": "*/*",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://one.43edu.ru/",
    "Cookie": COOKIES_STR
}
def get_grades():
    print("🔄 Стучимся в школьную базу...")
    try:
        response = requests.get(API_URL, headers=HEADERS, timeout=10)
        if response.status_code != 200:
            print(f"Ошибка доступа. Код: {response.status_code}.")
            return None
        data = response.json()
        if not data.get("success"):
            print("данные не получены")
            return None
        diary = data.get("data", {}).get("diary", {})
        grades_list = []
        for day_name, lessons in diary.items():
            for lesson in lessons:
                subject = lesson.get("subject", "Неизвестный предмет")
                mark = lesson.get("mark")
                if not mark and "marks" in lesson:
                    mark = ", ".join([str(m) for m in lesson["marks"]])
                if mark:
                    import re
                    clean_mark = re.sub(r'<[^>]+>', '', str(mark))  # Удаляем всё, что в скобках <>
                    clean_mark = re.sub(r'\s+', ' ', clean_mark).strip()  # Убираем лишние пробелы
                    grades_list.append({
                        "Дата": day_name,
                        "Предмет": subject,
                        "Оценка": clean_mark
                    })
        return grades_list
    except requests.exceptions.RequestException as e:
        print(f"Ошибка сети: {e}")
        return None
    except json.JSONDecodeError:
        print("Сайт вернул не JSON")
        return None
def save_to_csv(grades):
    if not grades:
        print("Оценок не найдено")       return
    filename = "my_grades.csv"
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=["Дата", "Предмет", "Оценка"], delimiter=";")
        writer.writeheader()
        writer.writerows(grades)
    print(f"Сохранено {len(grades)} записей в файл {filename}")
if __name__ == "__main__":
    grades = get_grades()
    if grades:
        save_to_csv(grades)