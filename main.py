from utils import add_numbers, multiply_numbers, greet_user

def main():
    print("=== Программа-калькулятор с приветствием ===")
    
    # Использование функций из utils.py
    name = input("Введите ваше имя: ")
    print(greet_user(name))
    
    print("\n--- Математические операции ---")
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))
    
    result_add = add_numbers(num1, num2)
    result_mul = multiply_numbers(num1, num2)
    
    print(f"Сумма: {num1} + {num2} = {result_add}")
    print(f"Произведение: {num1} × {num2} = {result_mul}")

if __name__ == "__main__":
    main()