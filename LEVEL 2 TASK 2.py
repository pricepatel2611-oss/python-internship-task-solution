import random

# Take range input from user
lower = int(input("Enter the lower bound: "))
upper = int(input("Enter the upper bound: "))

# Generate random number within range
secret_number = random.randint(lower, upper)

print(f"Guess the number between {lower} and {upper}!")

while True:
    try:
        guess = int(input("Enter your guess: "))

        if guess < lower or guess > upper:
            print("Please guess within the given range!")

        elif guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print("🎉 Congratulations! You guessed the correct number.")
            break

    except ValueError:
        print("Invalid input! Please enter a number.")  
