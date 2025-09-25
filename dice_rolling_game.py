import random

while True:
    roll_again = input('Roll the dice? (y/n): ').lower()
    if roll_again == 'n':
        print('Thanks for playing!')
        break
    elif roll_again == 'y':
        roll1 = random.randint(1, 6)
        roll2 = random.randint(1, 6)
        print(f'({roll1}, {roll2})')
    else:
        print('Invalid choice!')
