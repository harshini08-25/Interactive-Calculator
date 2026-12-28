
# Arithmetic Functions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Safe Number Input

def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Unit Conversion Factors

CONVERSION = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Unit Conversion Functions

def km_to_miles(km):
    return km * CONVERSION["km_to_miles"]


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def kg_to_pounds(kg):
    return kg * CONVERSION["kg_to_pounds"]


# Main Calculator Program

def main():

    while True:

        print("\n========== CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversion")
        print("6. Quit")

        choice = input("Enter your choice: ").strip()

        if choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":

            print("\n--- UNIT CONVERSION ---")
            print("1. KM to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. KG to Pounds")

            unit_choice = input("Choose conversion: ").strip()

            if unit_choice == "1":
                value = read_number("Enter kilometres: ")
                print("Miles:", km_to_miles(value))

            elif unit_choice == "2":
                value = read_number("Enter Celsius: ")
                print("Fahrenheit:", celsius_to_fahrenheit(value))

            elif unit_choice == "3":
                value = read_number("Enter kilograms: ")
                print("Pounds:", kg_to_pounds(value))

            else:
                print("Invalid conversion choice!")

        elif choice == "6":
            print("Thank you! Goodbye!")
            break

        else:
            print("Invalid choice! Enter 1 to 6.")


if __name__ == "__main__":
    main()
