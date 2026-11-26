GREEN = '\033[32m'
RESET = '\033[0m'
print(f"{GREEN}WELCOME TO CALCULATOR!{RESET}")
while True:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    d = int(input("Enter fourth number: "))
    operation = input("Choose an operation (+, -, * или /)")
    if operation == "+":
        print("Result:", a + b + c + d)
    elif operation == "-":
        print("Result:", a - b - c - d)
    elif operation == "*":
        print("Result:", a * b)
    elif operation == "/":
        if b == 0:
            print("ERROR")
        else:
            print("Result:", a / b)
    
