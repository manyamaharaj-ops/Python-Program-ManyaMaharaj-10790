


while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if choice == 1:
        try:
            n = int(input("Enter a number: "))

            if n < 2:
                print("Number must be 2 or greater.")
                continue

            # Prime check
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print(n, "is a Prime Number")
            else:
                print(n, "is not a Prime Number")

            # Prime factors
            print("Prime Factors:", end=" ")
            num = n
            i = 2

            while i <= num:
                if num % i == 0:
                    print(i, end=" ")
                    num = num // i
                else:
                    i += 1
            print()

        except ValueError:
            print("Invalid input!")

    elif choice == 2:
        try:
            n = int(input("Enter a number: "))

            # Armstrong check
            temp = n
            total = 0
            digits = len(str(abs(n)))

            while temp > 0:
                digit = temp % 10
                total += digit ** digits
                temp = temp // 10

            if n >= 0 and total == n:
                print(n, "is an Armstrong Number")
            else:
                print(n, "is not an Armstrong Number")

            # Palindrome check
            if str(n) == str(n)[::-1]:
                print(n, "is a Palindrome Number")
            else:
                print(n, "is not a Palindrome Number")

        except ValueError:
            print("Invalid input!")

    elif choice == 3:
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))

            # GCD calculation
            x, y = abs(a), abs(b)

            while y != 0:
                x, y = y, x % y

            gcd = x

            # LCM calculation
            if a == 0 or b == 0:
                lcm = 0
            else:
                lcm = abs(a * b) // gcd

            print("GCD =", gcd)
            print("LCM =", lcm)

        except ValueError:
            print("Invalid input!")

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))

            if rows <= 0:
                print("Enter a positive number.")
                continue

            # Nested loop pyramid
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

        except ValueError:
            print("Invalid input!")

    elif choice == 5:
        print("Future option is not available yet.")
        pass

    elif choice == 6:
        print("Program Ended.")
        break

    else:
        print("Invalid choice! Try again.")
        continue

