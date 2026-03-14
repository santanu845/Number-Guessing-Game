import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

attempts = 0

print("Guess the number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print("🎉 Congratulations! You guessed the correct number.")
        print("Total attempts:", attempts)
        break