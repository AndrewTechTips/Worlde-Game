import random
import json
import os
import enchant
from colorama import Fore, Style, init
from tabulate import tabulate

init(autoreset=True)
d = enchant.Dict("en_US")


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

    return {"games_played": 0, "wins": 0, "current_streak": 0, "max_streak": 0}


def save_stats(stats, file_path="stats.json"):
    with open(file_path, "w") as f:
        json.dump(stats, f)


def print_stats(games_played, win_rate, current_streak, max_streak):
    table_data = [[games_played, f"{win_rate:.1f}", current_streak, max_streak]]
    headers = ["Games Played", "Win Rate", "Current Streak", "Max Streak"]
    print(tabulate(table_data, headers, tablefmt="fancy_grid"))


def main():
    words_dict = load_words_from_json("words.json")

    if not words_dict:
        print(
            Fore.RED + "Error: The words.json file is missing. Please create it first."
        )
        return

    available_lengths = sorted(list(words_dict.keys()))
    stats = load_stats()

    while True:
        print(Fore.CYAN + Style.BRIGHT + "\n━━━ NEW GAME ━━━")
        print(f"Available word lengths: {', '.join(map(str, available_lengths))}")

        while True:
            length_str = input(
                Style.BRIGHT + "Choose word length: " + Style.RESET_ALL
            ).strip()

            if length_str.isdigit() and int(length_str) in available_lengths:
                chosen_length = int(length_str)
                break

            print(
                Fore.YELLOW + "Invalid length. Please choose from the available options"
            )

        correct_word = random.choice(list(words_dict[chosen_length]))

        tries = 6
        won = False

        while tries > 0:
            user_input = (
                input(Style.BRIGHT + "Word: " + Style.RESET_ALL).strip().lower()
            )

            if len(user_input) != chosen_length:
                print(
                    Fore.YELLOW
                    + f"Invalid input! The word must be exactly {chosen_length} letters long."
                )
                continue

            if not d.check(user_input):
                print(Fore.YELLOW + "Word not in dictionary! Try again!")
                continue

            result = return_result(correct_word, user_input)
            print("  " + result)

            if user_input == correct_word:
                won = True
                break

            tries -= 1

            if tries > 0:
                print(Fore.LIGHTBLACK_EX + f"Remaining tries: {tries}")

        stats["games_played"] += 1
        if won:
            print(Fore.GREEN + Style.BRIGHT + "\nYou won! Congratulations!")
            stats["wins"] += 1
            stats["current_streak"] += 1
            if stats["current_streak"] > stats["max_streak"]:
                stats["max_streak"] = stats["current_streak"]

        else:
            print(Fore.RED + Style.BRIGHT + f"Game over! The correct word was: {correct_word.upper()}")
            stats["current_streak"] = 0

        save_stats(stats)

        win_rate = (stats["wins"] / stats["games_played"]) * 100
        print(Fore.CYAN + Style.BRIGHT + "\n━━━ STATS ━━━")
        print_stats(
            stats["games_played"],
            win_rate,
            stats["current_streak"],
            stats["max_streak"],
        )

        play_again = input(Style.BRIGHT + "\nDo you want to play again? (y/n): " + Style.RESET_ALL).strip().lower()
        if play_again != "y":
            print(Fore.CYAN + "Thanks for playing! See you next time.")
            break


if __name__ == "__main__":
    main()
