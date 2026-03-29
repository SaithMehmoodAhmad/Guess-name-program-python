from random import randint
n = randint(1, 100)


a = -1
guesses = 1
while (a != n):
    a = int(input("Please Guess a number "))
    if (a > n):
        print(f"Guess Lower than {a}")
        guesses += 1
    elif (a < n):
        print(f"Guess Higher than {a}")
        guesses += 1

print(f"You Guessed the Number {n} in {guesses} attempts  ")
