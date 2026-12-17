GREEN = '\033[32m'
RESET = '\033[0m'
RED = '\033[31m'
print(f"{GREEN}WELCOME TO CALCULATOR!{RESET}")
while True:
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
    except ValueError:
        print(f"{RED}ERROR{RESET}")
        continue
    operation = input("Choose an operation (+, -, * или /)")
    if operation == "+":
        print("Result:", a + b)
    elif operation == "-":
        print("Result:", a - b)
    elif operation == "*":
        print("Result:", a * b)
    elif operation == "/":
        if b == 0:
            print(f"{RED}ERROR{RESET}")
        else:
            print("Result:", a / b)
    else:
        print(f"{RED}ERROR{RESET}")
    
