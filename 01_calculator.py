"""
Простой калькулятор в Terminal
Запущен: вабкодинг для GitHub портфолио
Услуга на Fiverr/Upwork: "Я напишу ваш скрипт за 1 день - $20"
"""

def calculate(operation, a, b):
    """Базовая операция"""
    try:
        return {
            "+": a + b,
            "-": a - b,
            "*": a * b,
            "/": a / b if b != 0 else "Ошибка: деление на ноль",
            "**": a ** b,
            "%": a % b if b != 0 else "Ошибка"
        }[operation]
    except Exception as e:
        return f"Ошибка: {e}"

def main():
    print("=== Простой калькулятор ===")
    print()
    while True:
        op = input("Операция (+ - * / ** %) или 'q' для выхода: ").strip()
        if op.lower() == 'q':
            print("До встречи! 👋")
            break

        a = float(input("Первое число: "))
        b = float(input("Второе число: "))

        result = calculate(operation, a, b)
        print(f"\nРезультат: {result}")
        print()

if __name__ == "__main__":
    main()
