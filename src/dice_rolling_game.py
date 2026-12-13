import random

roll_count = 0

while True:
    choice = input("Roll the dice? (y/n): ").lower()
    
    if choice == 'y':
        try:
            num_dice = int(input("How many dice would you like to roll? "))
        except ValueError:
            print("Please enter an integer.")
            continue
        dice = []
        for i in range(num_dice):
            dice.append(random.randint(1, 6))
            print(dice)
            roll_count += 1
    elif choice == 'n':
        print("You rolled the dice {roll_count} times!")
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice!")
    