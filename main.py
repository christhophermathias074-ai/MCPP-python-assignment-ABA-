#Q3: MAIN PROGRAM USING MYMATH MODULE

import mymath


def main():
    while True:
        print("\nMath Utilities")
        print("1 - Factorial")
        print("2 - Check if prime")
        print("3 - Reverse a number")
        print("4 - Exit")

        choice = input("Choose an option: ").strip()
        if choice == "4":
            print("Goodbye!")
            break
        if choice not in {"1", "2", "3"}:
            print("Invalid option. Please choose 1 through 4.")
            continue

        try:
            number = int(input("Enter an integer: "))
            if choice == "1":
                print(f"{number}! = {mymath.factorial(number)}")
            elif choice == "2":
                if mymath.is_prime(number):
                    print(f"{number} is prime.")
                else:
                    print(f"{number} is not prime.")
            else:
                print(f"Reversed number: {mymath.reverse_number(number)}")
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
