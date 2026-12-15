GREEN = '\033[32m'
RESET = '\033[0m'
print(f"{GREEN}ДОБРОПОЖАЛОВАТЬ В КАЛЬКУЛЯТОР!{RESET}")
while True:
    a = int(input("Введите первое число: "))
    b = int(input("Введите второе число: "))
    c = int(input("Введите третье число: "))
    d = int(input("Введите четвертое число: "))
    operation = input("Выберите действие (+, -, * или /)")
    if operation == "+":
        print("Ответ:", a + b + c + d)
    elif operation == "-":
        print("Ответ:", a - b - c - d)
    elif operation == "*":
        print("Ответ:", a * b)
    elif operation == "/":
        if b == 0:
            print("ОЩИБКА")
        else:
            print("Ответ:", a / b)
    
