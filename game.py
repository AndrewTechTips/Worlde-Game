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
    result = [""] * len(user_input)
    correct_counts = {}

    for char in correct_word:
        correct_counts[char] = correct_counts.get(char, 0) + 1

    for i, ch in enumerate(user_input):
        if ch == correct_word[i]:
            result[i] = Fore.GREEN + ch
            correct_counts[ch] -= 1

    for i, ch in enumerate(user_input):
        if result[i] == "":
            if correct_counts.get(ch, 0) > 0:
                result[i] = Fore.YELLOW + ch
                correct_counts[ch] -= 1
            else:
                result[i] = Fore.RED + ch

    return "".join(result)


def load_stats(file_path="stats.json"):
    if os.path.exists(file_path):
        try:
            with open(file_path, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            pass

    return {"games_played": 0, "wins": 0, "current_streak": 0}

def save_stats(stats, file_path = "stats.json"):
    with open(file_path, "w") as f:
        json.dump(stats, f)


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
