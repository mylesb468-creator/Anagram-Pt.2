import load_dictionary as ld
from collections import Counter

loaded_txt = ld.load('../Anagram/2of4brif.txt')
loaded_txt.append('a')
loaded_txt.append('i')
loaded_txt = sorted(loaded_txt)


user_name = input("Enter a name: ")

def process_choice(name):
    while True:
        choice = input("Make a choice else Enter to start over or # to end:")
        if choice == '':
            main()
        elif choice == '#':
            exit()
        else:
            candidate = ''.join(choice.lower().split())
        left_over_list = list(name)
        for letter in candidate:
            if letter in left_over_list:
                left_over_list.remove(letter)
        if len(name) - len(left_over_list) == len(candidate):
            break
        else:
            print("Won't work! Make another choice!")
    name = ''.join(left_over_list)
    return choice, name

def find_anagrams(name, word_list):
    nlm = Counter(name)
    anagrams = []
    for word in word_list:
        test = ''
        wlm = Counter(word.lower())
        for letter in word:
            if wlm[letter] <= nlm[letter]:
                test += letter
        if Counter(test) == wlm:
            anagrams.append(word)
    print(*anagrams, sep='\n')
    print()
    print(f"Remaining letters = {name}")
    print(f"Number of remaining letters = {len(name)}")
    print(f"Number of remaining real word anagrams = {len(anagrams)}")

def main():
    name = ''.join(user_name.lower().split())
    name = name.replace('-', '')
    phrase = ''
    running = True
    limit = len(name)

    while running:
        temp_phrase = phrase.replace(' ', '')
        if len(temp_phrase) < limit:
            print(f"Length of anagram phrase: {len(temp_phrase)}")

            find_anagrams(name, loaded_txt)
            print("Current anagram phrase:", end="")
            print(phrase)

            choice, name = process_choice(name)
            phrase += choice + ' '

        elif len(temp_phrase) == limit:
            print("FINISHED")
            print("Anagram of name = ", end="")
            print(phrase)
            print()
            try_again = input('\n\nTry Again? (Press Enter else "n" to quit)\n')
            if try_again == 'n':
                running = False
                exit()
            else:
                main()

if __name__ == '__main__':
    main()

