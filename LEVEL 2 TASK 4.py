def fibonacci(n):
    a, b = 0, 1

    print("Fibonacci Sequence:")

    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b


# Take input from user
terms = int(input("Enter the number of terms: "))

# Check for valid input
if terms <= 0:
    print("Please enter a positive integer.")
else:
    fibonacci(terms)
