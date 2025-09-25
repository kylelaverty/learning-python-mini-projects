# generate random number betweeen 1 and 100
# invalid number gets result
# too high or too low
import random

randomNumber = random.randint(1, 100)

while True:
    try:
        guess = int(input('Guess the number between 1 and 100: '))

        if guess < 1 or guess > 100:
            print('Number is outside of allowed range of 1 to 100')
        elif guess < randomNumber:
            print('Too low!')
        elif guess > randomNumber:
            print('Too high!')
        else:
            print('Congratulations! You guessed the number.')
            break
    except ValueError:
        print('Please enter a valid number')
