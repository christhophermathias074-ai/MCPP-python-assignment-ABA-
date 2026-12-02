
#Q1:SIMPLE CALCULATOR

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def main():
    while True:
        print("\nSimple Calculator")
        print("1 - Add")
        print("2 - Subtract")
        print("3 - Multiply")
        print("4 - Divide")
        print("5 - Exit")

        choice = input("Choose an option: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice not in {"1", "2", "3", "4"}:
            print("Invalid option. Please choose 1 through 5.")
            continue

        try:
            first = float(input("Enter the first number: "))
            second = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        operations = {
            "1": ("Result", add),
            "2": ("Result", subtract),
            "3": ("Result", multiply),
            "4": ("Result", divide),
        }
        _, operation = operations[choice]
        result = operation(first, second)

        if choice == "4" and second == 0:
            print("Cannot divide by zero.")
        else:
            print(f"Result: {result}")


if __name__ == "__main__":
    main()
