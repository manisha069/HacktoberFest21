# Simple Calculator Program

# This function adds two numbers
def add(x, y):
    return x + y

# This function subtracts two numbers
def subtract(x, y):
    return x - y

# This function multiplies two numbers
def multiply(x, y):
    return x * y

# This function divides two numbers (with error handling)
def divide(x, y):
    if y == 0:
        print("Error: Division by zero is not allowed.")
        return None
    return x / y


print("===== Simple Calculator =====")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("=============================")

while True:
    # take input from the user
    choice = input("Enter choice (1/2/3/4): ")

    # check if choice is valid
    if choice in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number! Please enter valid numeric values.\n")
            continue

        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")

        elif choice == '2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")

        elif choice == '3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")

        elif choice == '4':
            result = divide(num1, num2)
            if result is not None:
                print(f"{num1} / {num2} = {result}")

        # ask user for next calculation
        next_calculation = input("Do you want to perform another calculation? (yes/no): ").lower()
        if next_calculation == "no":
            print("Exiting calculator... Goodbye!")
            break
        print()

    else:
        print("Invalid input! Please select a valid operation.\n")
