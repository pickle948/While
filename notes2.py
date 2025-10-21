import random
from enum import nonmember

print('=== Guess The Number ===')

secret = random.randint(1, 20)
attempt = 0
guess = None

while guess != secret and attempt <= 2:
    attempt += 1
    guess = int(input("Guess a number between 1 and 20: "))

    if guess < secret:
        print(f"{guess} is too low.")
        continue

    if guess > secret:
        print(f"{guess} is too high.")

if guess == secret:
    print(f"You guessed the secret number {guess} in {attempt} attempts!")
else:
    print(f"You failed to guess the secret number {secret} in {attempt} attempts.")