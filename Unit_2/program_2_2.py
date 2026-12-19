


operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# Recursive List Sum
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])


# Default and keyword arguments
def calculate(a, b=10):
    global operations
    operations += 1
    return a + b


# Local and global scope
def show_operations():
    local_value = 5
    print("Local Value:", local_value)
    print("Global Operations:", operations)


while True:
    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Function Arguments and Scope")
    print("5. Data Transformation Pipeline")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter number: "))

        if n < 0:
            print("Enter a non-negative number!")
        else:
            print("Fibonacci Sequence:")
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

    elif choice == "2":
        n = int(input("Enter number: "))

        if n < 0:
            print("Enter a non-negative number!")
        else:
            print("Factorial:", factorial(n))

    elif choice == "3":
        numbers = list(map(int, input(
            "Enter numbers separated by space: "
        ).split()))

        print("List Sum:", list_sum(numbers))

    elif choice == "4":
        print("Default Argument Result:", calculate(20))
        print("Keyword Argument Result:", calculate(b=5, a=15))
        show_operations()

    elif choice == "5":
        numbers = list(map(int, input(
            "Enter numbers separated by space: "
        ).split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        evens = list(filter(lambda x: x % 2 == 0, clean))

        # Square values
        squared = list(map(lambda x: x ** 2, evens))

        # Apply 10% discount
        discounted = list(map(lambda x: x * 0.90, squared))

        print("Original List:", numbers)
        print("Clean List:", clean)
        print("Even Numbers:", evens)
        print("Squared Values:", squared)
        print("Discounted Values:", discounted)

    elif choice == "6":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")

