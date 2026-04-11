import random
import json
import os
from colorama import Fore, init

init(autoreset=True)


def load_words_from_json(file_path="words.json"):
    try:
        with open(file_path, "r") as file:
            data = json.load(file)
            return {int(length): set(words) for length, words in data.items()} 
    except FileNotFoundError:
        return None

def return_result(correct_word, user_input):
    result = []

    for i, ch in enumerate(user_input):
        if ch == correct_word[i]:
            result.append(Fore.GREEN + ch)
        elif ch in correct_word:
            result.append(Fore.YELLOW + ch)
        else:
            result.append(Fore.RED + ch)

    return "".join(result)


def main():
    correct_word = get_random_word("words.csv")
    tries = 6

    while tries > 0:
        user_input = input("Word: ").strip().lower()

        if not validate_input(user_input, len(correct_word)):
            print("Invalid input! Try again")
            continue

        result = return_result(correct_word, user_input)
        print(result)

        if user_input == correct_word:
            print("You won!")
            return

        tries -= 1
        print(f"Remaining tries: {tries}")

    print(f"The correct word was {correct_word}")


if __name__ == "__main__":
    main()
