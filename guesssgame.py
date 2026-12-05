import random


def read_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def guessGame(lower_limit, upper_limit):
    answer = random.randint(lower_limit, upper_limit)
    chances = 5
    print(f"You have {chances} chances to guess the number.")
    for attempt in range(1, chances + 1):
        guess = read_number("Guess a number: ")
        if guess == answer:
            print(f"Correct! You guessed the number on attempt {attempt}.")
            return answer
        print("Too low." if guess < answer else "Too high.")

    print(f"The number was {answer}.")
    return answer


if __name__ == "__main__":
    lower_limit = read_number("Enter the lower bound: ")
    upper_limit = read_number("Enter the upper bound: ")
    if upper_limit - lower_limit < 5:
        print("Choose bounds at least 5 apart.")
    else:
        guessGame(lower_limit, upper_limit)
