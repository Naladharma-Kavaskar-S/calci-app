def calculator():
    print("=== Simple Python Calculator ===")
    print("Type 'exit' to quit.\n")

    while True:
        # Get user input
        expression = input("Enter calculation: ")

        # Exit condition
        if expression.lower() == 'exit':
            print("Goodbye!")
            break

        try:
            # Evaluate the expression safely
            result = eval(expression)
            print("Result:", result)
        except Exception as e:
            print("Invalid input, please try again.")

# Run the calculator
if __name__ == "__main__":
    calculator()