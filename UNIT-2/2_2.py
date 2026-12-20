
# Unit 2 - Q2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

# Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

# Recursive Binary Search
def binary_search(lst, key, low=0, high=None):
    if high is None:
        high = len(lst) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid-1)
    else:
        return binary_search(lst, key, mid+1, high)

# Default and keyword arguments
def display(name="Student", message="Welcome"):
    print(message, name)

# Local and global scope
def track_operation():
    global operations
    operations += 1
    local_count = 1
    print("Local operations:", local_count)
    print("Global operations:", operations)

# Data transformation pipeline
def data_pipeline():
    nums = list(map(int, input("Enter numbers separated by space: ").split()))

    # Remove negative numbers
    clean = list(filter(lambda x: x >= 0, nums))

    # Extract even numbers
    evens = list(filter(lambda x: x % 2 == 0, clean))

    # Square the even numbers
    squared = list(map(lambda x: x ** 2, evens))

    # Apply 10% discount
    discounted = list(map(lambda x: x * 0.9, squared))

    print("Original List:", nums)
    print("Cleaned List:", clean)
    print("Even Numbers:", evens)
    print("Squared Values:", squared)
    print("After 10% Discount:", discounted)

# Main Menu
while True:
    print("\n===== FUNCTIONAL DATA TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Track Operations")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        print("Fibonacci:", [fibonacci(i) for i in range(n)])

    elif choice == 2:
        n = int(input("Enter a number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        lst = list(map(int, input("Enter list elements: ").split()))
        print("List Sum:", list_sum(lst))

    elif choice == 4:
        lst = sorted(list(map(int, input("Enter sorted list elements: ").split())))
        key = int(input("Enter element to search: "))
        result = binary_search(lst, key)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found")

    elif choice == 5:
        display()
        display(name="Rahul", message="Hello")

    elif choice == 6:
        data_pipeline()

    elif choice == 7:
        track_operation()

    elif choice == 8:
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")

    if choice != 8 and 1 <= choice <= 7:
        operations += 1

print("Total operations executed:", operations)
