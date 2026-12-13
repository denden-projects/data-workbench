import random

num = random.randint(0, 100)

while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess == num:
        print("Congratulations! You guessed the number!")
        break
    elif guess < num: 
        print("Too low!")
    else:
        print("Too high!")
