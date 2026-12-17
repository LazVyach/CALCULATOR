GREEN = '\033[32m'
RESET = '\033[0m'
RED = '\033[31m'
print(f"{GREEN}ДОБРОПОЖАЛОВАТЬ В КАЛЬКУЛЯТОР!{RESET}")
while True:
    try:
        a = int(input("Введите первое число: "))
        b = int(input("Введите второе число: "))
    except ValueError:
        print(f"{RED}ОШИБКА{RESET}")
        continue
    operation = input("Выберите действие (+, -, * или /)")
    if operation == "+":
        print("Ответ:", a + b)
    elif operation == "-":
        print("Ответ:", a - b)
    elif operation == "*":
        print("Ответ:", a * b)
    elif operation == "/":
        if b == 0:
            print(f"{RED}ОШИБКА{RESET}")
        else:
            print("Ответ:", a / b)
    else:
        print(f"{RED}ОШИБКА{RESET}")  
