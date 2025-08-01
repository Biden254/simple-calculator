"""
    A simple calculator that takes two numbers and an operator from the user
    and prints the result.
"""
def simple_calculator():
    try:
        # Get the first number from the user
        num1_str = input("Enter the first number: ")
        num1 = float(num1_str)

        # Get the second number from the user
        num2_str = input("Enter the second number: ")
        num2 = float(num2_str)

        # Get the desired operation from the user
        operation = input("Enter the operation (+, -, *, /): ")

        # Perform the calculation based on the chosen operation
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            # Handle the special case of division by zero
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                return
            result = num1 / num2
        else:
            print("Invalid operation. Please use one of +, -, *, /.")
            return

        # Display the result in a clear format using f-string
        print(f"{num1} {operation} {num2} = {result}")

    except ValueError:
        print("Invalid input. Please ensure you enter numbers.")

if __name__ == "__main__":
    simple_calculator()
