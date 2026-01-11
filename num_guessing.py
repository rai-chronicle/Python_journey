import random
low_range = 1
high_range = 100
answer = random.randint(low_range, high_range)
guesses = 0
is_running = True

print("***Welcome to python number guessing game***")
print(f"Guess between the number {low_range} and {high_range}")

while is_running:

    guess = input("Enter you guess: ")
    

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < low_range or guess > high_range:
            print("Number is out of range!")
            print(f"Please guess between the number {low_range} and {high_range}")
            
        elif guess < answer:
            print("Too low! Try again.")

        elif guess > answer:
            print("Too high! Try again.")

        else:
            print(f"You Win! The answer was {answer}")
            print(f"Your guesses: {guesses}")
            is_running = False

    else:
        print("Invalid guess!!")
        print(f"Please guess between the number {low_range} and {high_range}")
