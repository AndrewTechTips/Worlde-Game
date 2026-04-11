from colorama import Fore, Style, init
import re

init(autoreset=True)


def validate_input(word):
    return re.fullmatch(r"[a-zA-Z]{6}", word) is not None


def return_result(correct_word, user_input):
    result = []

    for i, ch in enumerate(user_input):
        if ch == correct_word[i]:
            result.append(Fore.GREEN + ch)
        elif ch in correct_word:
            result.append(Fore.YELLOW + ch)
        else:
            result.append(Fore.RED + ch)

    return result


def main():
    correct_word = "python"
    tries = 6

    while tries > 0:
        user_input = input("Word: ").strip().lower()
    
        if not validate_input(user_input):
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
