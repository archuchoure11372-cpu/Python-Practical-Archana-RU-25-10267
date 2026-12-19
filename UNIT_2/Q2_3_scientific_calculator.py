# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 2
# Question: 2.3

import math


# ---------- CUSTOM EXCEPTIONS ----------
class NegativeSqrtError(Exception):
    """Negative number ka square root nikalne par."""
    pass


class NegativeLogError(Exception):
    """Zero ya negative number ka log nikalne par."""
    pass


# ---------- HISTORY (in-memory list of dictionaries) ----------
history = []


# ---------- CALCULATOR FUNCTIONS ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b                      # b = 0 par ZeroDivisionError aayega


def power(a, b):
    return math.pow(a, b)             # bahut bada result par OverflowError


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(a)


def logarithm(a):
    if a <= 0:
        raise NegativeLogError("Logarithm is defined only for positive numbers")
    return math.log10(a)


def trig(func, degrees):
    radians = math.radians(degrees)   # degree ko radian mein badla
    return func(radians)


# ---------- INPUT HELPER ----------
def read_number(prompt):
    return float(input(prompt))       # galat input par ValueError


# ---------- SHOW HISTORY ----------
def show_history():
    if not history:
        print("No calculations yet.")
        return
    print("\n--- Calculation History ---")
    for i, record in enumerate(history, start=1):
        print(f"{i}. {record['operation']} -> {record['result']}")


# ---------- MAIN MENU ----------
while True:
    print("\n========== SCIENTIFIC CALCULATOR ==========")
    print("1. Add          2. Subtract     3. Multiply")
    print("4. Divide       5. Power        6. Square root")
    print("7. Logarithm    8. Sine         9. Cosine")
    print("10. Tangent     11. History     12. Exit")
    choice = input("Enter your choice (1-12): ")

    if choice == "12":
        print("Calculator closed.")
        break

    if choice == "11":
        show_history()
        continue

    if choice not in [str(i) for i in range(1, 11)]:
        print("Invalid choice, try again.")
        continue

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            if choice == "1":
                result, text = add(a, b), f"{a} + {b}"
            elif choice == "2":
                result, text = subtract(a, b), f"{a} - {b}"
            elif choice == "3":
                result, text = multiply(a, b), f"{a} * {b}"
            elif choice == "4":
                result, text = divide(a, b), f"{a} / {b}"
            else:
                result, text = power(a, b), f"{a} ^ {b}"

        elif choice == "6":
            a = read_number("Enter number: ")
            result, text = square_root(a), f"sqrt({a})"

        elif choice == "7":
            a = read_number("Enter number: ")
            result, text = logarithm(a), f"log10({a})"

        else:   # 8, 9, 10 trigonometry
            a = read_number("Enter angle in degrees: ")
            if choice == "8":
                result, text = trig(math.sin, a), f"sin({a})"
            elif choice == "9":
                result, text = trig(math.cos, a), f"cos({a})"
            else:
                result, text = trig(math.tan, a), f"tan({a})"

    except ValueError:
        print("Error: Please enter a valid number.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large to calculate.")
    except NegativeSqrtError as e:
        print("Error:", e)
    except NegativeLogError as e:
        print("Error:", e)
    else:
        # sirf tab chalta hai jab koi error na aaye
        print(f"Result: {text} = {result:.4f}")
        history.append({"operation": text, "result": round(result, 4)})
    finally:
        # har baar chalta hai (error aaye ya na aaye)
        print(f"[Audit] Valid calculations stored: {len(history)}")