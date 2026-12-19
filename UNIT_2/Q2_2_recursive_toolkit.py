# Name: Archana choure
# Roll no: RU-25-10267
# Unit: 2
# Question: 2.2

# ---------- GLOBAL VARIABLE (scope demo) ----------
total_operations = 0


# ---------- (a) RECURSIVE FUNCTIONS ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst):
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    else:
        return binary_search(lst, target, low, mid - 1)


# ---------- (b) DEFAULT / KEYWORD ARGS + SCOPE ----------
def calculate(a, b=10, operation="add"):
    """b has a default value, operation is used as keyword argument."""
    global total_operations          # global variable ko change karne ke liye
    total_operations += 1
    local_result = 0                 # local variable, sirf function ke andar
    if operation == "add":
        local_result = a + b
    elif operation == "sub":
        local_result = a - b
    elif operation == "mul":
        local_result = a * b
    elif operation == "div":
        local_result = a / b if b != 0 else "Cannot divide by zero"
    else:
        local_result = "Invalid operation"
    return local_result


# ---------- (c) LAMBDA + FILTER + MAP PIPELINE ----------
def data_pipeline(data):
    # Step 1: negative numbers hatao
    cleaned = list(filter(lambda x: x >= 0, data))
    # Step 2: sirf even numbers nikalo
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    # Step 3: 10% discount lagao (map + lambda)
    discounted = list(map(lambda x: x * 0.9, cleaned))
    # Step 4: square nikalo
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared


def get_list():
    return [float(x) for x in input("Enter numbers separated by space: ").split()]


# ---------- MENU ----------
while True:
    print("\n========== MAIN MENU ==========")
    print("1. Fibonacci series (recursion)")
    print("2. Factorial (recursion)")
    print("3. Recursive list sum")
    print("4. Recursive binary search")
    print("5. Calculator (default/keyword args, scope)")
    print("6. Data pipeline (lambda, filter, map)")
    print("7. Exit")
    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        n = int(input("How many terms? "))
        print("Fibonacci:", [fibonacci(i) for i in range(n)])

    elif choice == "2":
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial of negative number is not defined.")
        else:
            print(f"Factorial of {n} = {factorial(n)}")

    elif choice == "3":
        nums = get_list()
        print("Sum =", recursive_sum(nums))

    elif choice == "4":
        nums = sorted(int(x) for x in input("Enter numbers separated by space: ").split())
        target = int(input("Enter number to search: "))
        print("Sorted list:", nums)
        pos = binary_search(nums, target, 0, len(nums) - 1)
        print(f"Found at index {pos}" if pos != -1 else "Not found")

    elif choice == "5":
        x = float(input("Enter first number: "))
        print("Using default b (10):", calculate(x))                       # default argument
        y = float(input("Enter second number: "))
        op = input("Operation (add/sub/mul/div): ")
        print("Using keyword args:", calculate(a=x, operation=op, b=y))    # keyword arguments
        print("Total operations so far (global):", total_operations)

    elif choice == "6":
        nums = get_list()
        cleaned, evens, discounted, squared = data_pipeline(nums)
        print("Without negatives :", cleaned)
        print("Even numbers      :", evens)
        print("10% discounted    :", discounted)
        print("Squared values    :", squared)

    elif choice == "7":
        print("Program ended. Bye!")
        break

    else:
        print("Invalid choice, try again.")