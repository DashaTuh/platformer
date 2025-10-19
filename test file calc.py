def calculator():
    print("=== КАЛЬКУЛЯТОР ===")
    print("Доступные операции: +, -, *, /, //, %, **")
    print("-" * 20)

    try:
        # Ввод данных
        a = float(input("Введите первое число: "))
        operation = input("Введите операцию (+, -, *, /, //, %, **): ").strip()
        b = float(input("Введите второе число: "))

        # Выполнение операции
        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "*":
            result = a * b
        elif operation == "/":
            if b == 0:
                print("❌ Ошибка: деление на ноль!")
                return
            result = a / b
        elif operation == "//":
            if b == 0:
                print("❌ Ошибка: деление на ноль!")
                return
            result = a // b
        elif operation == "%":
            if b == 0:
                print("❌ Ошибка: деление на ноль!")
                return
            result = a % b
        elif operation == "**":
            result = a ** b
        else:
            print(f"❌ Неизвестная операция: {operation}")
            return

        # Вывод результата в консоль
        print("\n" + "="*30)
        print(f"Выражение: {a} {operation} {b}")
        print(f"Результат: {result}")
        print("="*30)

    except ValueError:
        print("❌ Ошибка: введите корректные числа!")
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")

# Запуск калькулятора
if __name__ == "__main__":
    calculator()