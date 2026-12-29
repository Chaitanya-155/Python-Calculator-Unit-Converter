
# Interactive Calculator & Unit Converter
# Python Programming Project 01

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to safely read numbers
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Unit conversion menu
def conversion_menu():
    while True:
        print("\n----- UNIT CONVERTER -----")
        print("1. Kilometers to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "2":
            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", round(
                celsius_to_fahrenheit(celsius), 2
            ))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", round(kg_to_pounds(kg), 2))

        elif choice == "4":
            break

        else:
            print("Invalid choice! Select 1 to 4.")


# Main calculator function
def main():

    while True:
        print("\n================================")
        print("   INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")
        print("================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):

            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)

            elif choice == "2":
                result = subtract(num1, num2)

            elif choice == "3":
                result = multiply(num1, num2)

            elif choice == "4":
                result = divide(num1, num2)

            print("Result:", result)

        elif choice == "5":
            conversion_menu()

        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution starts here
if __name__ == "__main__":
    main()
