from colorama import Fore, Style, init

init(autoreset=True)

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
                result += Fore.WHITE + user_input[i]
        
        tries -= 1
        print(result)
    
    print(result)

if __name__ == "__main__":
    main()