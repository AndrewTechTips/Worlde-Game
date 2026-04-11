from colorama import Fore, Style, init
import re

init(autoreset=True)

def validate_input():
    return re.match(r"[a-zA-Z]{6}") is not None
    

def main():
    correct_word = "python"
    tries = 6

    while(tries != 0):
        user_input = input()
        result = ""

        for i in range(len(correct_word)):
            if user_input[i] == correct_word[i]:
                result += Fore.GREEN + user_input[i]
            elif user_input[i] in correct_word:
                result += Fore.YELLOW + user_input[i]
            else:
                result += Fore.RED + user_input[i]
            
        if user_input == correct_word:
            break
        
        tries -= 1
        print(result)
    
    print(result)

if __name__ == "__main__":
    main()