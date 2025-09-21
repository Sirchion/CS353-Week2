def print_menu():
    print("1: Add two numbers")
    print("2: Subtract two numbers")
    print("3: Multiply two numbers")
    print("4: Divide two numbers")
    print("5: Square root of number")
    print("6: exit")

def add_numbers(num1, num2):
    return num1 + num2

def subtract_numbers(num1, num2):
    return num1 - num2

def multiply_numbers(num1, num2):
    return num1 * num2

def divide_numbers(num1, num2):
    return num1 / num2

def square_root(num1):
    return num1 ** (1 / 2)

def driver_function():
    print_menu()
    choice = int(input("Enter your choice: "))

    exit_loop = True
    while exit_loop:
        if choice == 1:
            add_num1 = int(input("Enter first number: "))
            add_num2 = int(input("Enter second number: "))
            print("Result: {}".format(add_numbers(add_num1, add_num2)))
        elif choice == 2:
            subtract_num1 = int(input("Enter first number: "))
            subtract_num2 = int(input("Enter second number: "))
            print("Result: {}".format(subtract_numbers(subtract_num1, subtract_num2)))
        elif choice == 3:
            multiply_num1 = int(input("Enter first number: "))
            multiply_num2 = int(input("Enter second number: "))
            print("Result: {}".format(multiply_numbers(multiply_num1, multiply_num2)))
        elif choice == 4:
            divide_num1 = int(input("Enter first number: "))
            divide_num2 = int(input("Enter second number: "))
            print("Result: {}".format(divide_numbers(divide_num1, divide_num2)))
        elif choice == 5:
            square_root(int(input("Enter number to square root: ")))
        elif choice == 6:
            exit_loop = False
