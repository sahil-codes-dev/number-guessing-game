import random
print("welcome to the number guessing game!")
print("I have selected a number between 1 and 100. You have to guess it.")
print("Try to guess it!")
number = random.randint(1, 100)
tries = 0
while True:
    guess = int(input("Enter your guess: "))
    tries += 1
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed the number {number} in {tries} tries.")
        break