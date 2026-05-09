# Number guessing game - following Tech with Tim tutorial

# Importing module
import random

top_of_range = input("Type a number: ")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)
    if top_of_range <= 0:
        print("Please type a number greater than 0 next time")
        quit()
else:
    print("Please type a number")
    quit()

# randrange - starting number to stop number -1
# randint - starting number to stop number
random_number = random.randint(0, top_of_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Guess a number: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Please type a number")
        continue

    if user_guess == random_number:
        print("You guessed the number")
        break
# elif statement
    elif user_guess > random_number:
        print("Your guess is too high")
    else:
        print("Your guess is too low")

print("You got it in", guesses, "guesses")