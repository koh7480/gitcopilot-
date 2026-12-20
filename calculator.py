# Simple Python Calculator

def calculator():
    print("=== Simple Calculator ===")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    choice = input("Choose an operation (1/2/3/4): ")

    if choice not in ("1", "2", "3", "4"):
        print("Invalid operation!")
        return

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numbers!")
        return

    if choice == "1":
        result = num1 + num2
    elif choice == "2":
        result = num1 - num2
    elif choice == "3":
        result = num1 * num2
    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
            return
        result = num1 / num2

    print("Result:", result)


calculator()