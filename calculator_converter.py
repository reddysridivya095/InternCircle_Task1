
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


while True:
    print("================================")
    print("   INTERACTIVE CALCULATOR")
    print("     & UNIT CONVERTER")
    print("================================")

    print("1. Basic Calculator")
    print("2. Kilometers to Miles")
    print("3. Celsius to Fahrenheit")
    print("4. Currency Converter")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        operator = input("Choose operation (+, -, *, /): ")

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero is not allowed!")
                continue
        else:
            print("Invalid operator!")
            continue

        print("Result:", result)

    elif choice == "2":
        km = get_number("Enter distance in kilometers: ")
        miles = km * 0.621371
        print("Distance in miles:", round(miles, 2))

    elif choice == "3":
        celsius = get_number("Enter temperature in Celsius: ")
        fahrenheit = (celsius * 9 / 5) + 32
        print("Temperature in Fahrenheit:", round(fahrenheit, 2))

    elif choice == "4":
        print("Currency Converter")
        print("1. INR to USD")
        print("2. USD to INR")

        currency_choice = input("Choose conversion: ")

        exchange_rate = 92.86

        if currency_choice == "1":
            amount = get_number("Enter amount in INR: ")
            converted = amount / exchange_rate
            print("Amount in USD:", round(converted, 2))

        elif currency_choice == "2":
            amount = get_number("Enter amount in USD: ")
            converted = amount * exchange_rate
            print("Amount in INR:", round(converted, 2))

        else:
            print("Invalid currency choice!")

    elif choice == "5":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")
