from random import randint
from os import system


def select_word():
    file = open("words.txt", "r")
    words = file.readlines()
    i = randint(0, len(words) - 1)
    file.close()

    return words[i]


def play():
    word = select_word()
    progress = ""
    for i in range(len(word) - 1):
        # print("-" + " ", end="")
        progress += "?"

    guessed_letters = []
    # all_letters = []
    fails = 0

    print(progress)

    # for i in word:
    #   all_letters.append(i)

    while True:
        _ = system('clear')
        print(word)
        #print(len(word))
        print(guessed_letters)

        if fails >= 8:
            print("You Loose!")
            print("The word was " + word)
            break

        print(progress)

        guess = input("Guess a letter: ")
        if guess not in guessed_letters:
            guessed_letters.append(guess)

        if str.lower(guess) in word:
            print(f'The letter {guess} in word')
            for i in range(0,len(word)-1):
                if str.lower(guess) == word[i]:
                    progressStart = progress[:i]
                    progressEnd = progress[i + 1:]
                    progress = progressStart + guess + progressEnd
                    if progress+"\n" == word:
                        print("You win!")
                        break
        else:
            print(f'The letter {guess} is not in word')
            fails = fails + 1


if __name__ == "__main__":
    play()
