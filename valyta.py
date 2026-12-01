import requests
def get_exchange_rate(from_currency: str, to_currency: str) -> float | None:
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["rates"].get(to_currency)
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None
def main() -> None:
    print("💱 Конвертер валют")
    print("Доступные валюты: RUB( российские рубли), USD(доллары) , EUR(евро), KZT(тенге), BYN(белорусские рубли)")
    from_curr = input("Из какой валюты переводим? (например, RUB): ").upper().strip()
    to_curr = input("В какую валюту переводим? (например, USD): ").upper().strip()
    try:
        amount = float(input(f"Сколько {from_curr} у тебя есть? "))
    except ValueError:
        print("Ошибка: нужно ввести число.")
        return
    rate = get_exchange_rate(from_curr, to_curr)
    if rate:
        result = amount * rate
        print(f"\n{amount:.2f} {from_curr} = {result:.2f} {to_curr}")
        print(f"(Курс: 1 {from_curr} = {rate:.4f} {to_curr})")
    else:
        print("Не удалось получить курс. Проверь название валюты.")
if __name__ == "__main__":
    main()