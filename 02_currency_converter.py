"""
Конвертер валют (простой, без API)
Запущен: вабкодинг для GitHub портфолио
Услуга на Fiverr/Upwork: "Конвертер валют за 1 день - $25"
"""

# Запасные курсы (в долларах США)
CURRENCIES = {
    'USD': 1.0,
    'EUR': 0.92,
    'RUB': 90.0,
    'GBP': 0.79,
    'JPY': 148.0,
    'CNY': 7.2,
    'KRW': 1320.0,
}

def convert(amount, from_currency, to_currency):
    """Конвертация валют"""
    try:
        amount = float(amount)
        if from_currency not in CURRENCIES or to_currency not in CURRENCIES:
            return f"Ошибка: валюта '{from_currency}' или '{to_currency}' не найдена"

        usd = amount / CURRENCIES[from_currency]
        result = usd * CURRENCIES[to_currency]
        return f"{amount} {from_currency} = {result:.2f} {to_currency}"
    except Exception as e:
        return f"Ошибка: {e}"

def main():
    print("=== Конвертер валют ===")
    print()

    # Вывод списка валют
    print("Доступные валюты:")
    for currency, rate in CURRENCIES.items():
        print(f"  {currency}: 1 = {rate}")
    print()

    while True:
        amount_str = input("Введите сумму: ").strip()
        if not amount_str or amount_str.lower() == 'q':
            print("До встречи! 👋")
            break
        amount = float(amount_str)

        from_curr = input("Откуда (USD/EUR/RUB/GBP/JPY/CNY/KRW): ").strip().upper()
        to_curr = input("Куда: ").strip().upper()

        result = convert(amount, from_curr, to_curr)
        print(f"\nРезультат: {result}")
        print()

if __name__ == "__main__":
    main()
