
# Unit 2 - Q2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

history = []

# Custom Exception
class NegativeSqrtError(Exception):
    pass

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 10:
            print("Exiting Calculator...")
            break

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
                operation = "Addition"

            elif choice == 2:
                result = a - b
                operation = "Subtraction"

            elif choice == 3:
                result = a * b
                operation = "Multiplication"

            elif choice == 4:
                result = a / b
                operation = "Division"

            else:
                result = math.pow(a, b)
                operation = "Power"

        elif choice == 6:
            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError("Cannot find square root of negative number")

            result = math.sqrt(a)
            operation = "Square Root"

        elif choice == 7:
            a = float(input("Enter number: "))
            result = math.log(a)
            operation = "Logarithm"

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))
            operation = "Sine"

        elif choice == 9:
            a = float(input("Enter angle in degrees: "))
            result = math.cos(math.radians(a))
            operation = "Cosine"

        else:
            raise ValueError("Invalid menu choice")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except ZeroDivisionError:
        print("Error: Division by zero is not allowed!")

    except ValueError as e:
        print("Value Error:", e)

    except OverflowError:
        print("Error: Result is too large!")

    else:
        print(operation, "Result:", result)
        history.append((operation, result))

    finally:
        print("Audit Status: Calculation attempt completed")

# Display calculation history
print("\n===== CALCULATION HISTORY =====")

for item in history:
    print(item[0], "=", item[1])

print("Total Valid Calculations:", len(history))
