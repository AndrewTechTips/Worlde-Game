from colorama import Fore, Style, init
import re

init(autoreset=True)


def validate_input(word):
    return re.fullmatch(r"[a-zA-Z]{6}", word) is not None


def return_result(correct_word, user_input):
    result = ""

    for i in range(len(correct_word)):
        if user_input[i] == correct_word[i]:
            result += Fore.GREEN + user_input[i]
        elif user_input[i] in correct_word:
            result += Fore.YELLOW + user_input[i]
        else:
            result += Fore.RED + user_input[i]

    return result


def main():
    correct_word = "python"
    tries = 6

    while tries != 0:
        user_input = input("Word: ")
        result = return_result(correct_word, user_input)

        if user_input == correct_word:
            print(result)
            break
        else:
            print(result)
            tries -= 1


if __name__ == "__main__":
    main()
