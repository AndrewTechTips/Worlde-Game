from colorama import Fore, Style, init
import re
import random

init(autoreset=True)

def get_random_word(file_path):
    chosen = None

    with open(file_path) as file:
        for i, line in enumerate(file):
            if random.randint(0, i) == 0:
                chosen = line.strip()
    
    return chosen


def validate_input(word, expected_length):
    return re.fullmatch(rf"[a-zA-Z]{{{expected_length}}}", word) is not None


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
