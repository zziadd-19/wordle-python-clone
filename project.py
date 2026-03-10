import random
import time
import inflect
p = inflect.engine()

def main():


    print("\n\n\n")
    print("Welcome to Wordle")
    enter = input("To start, press Enter! ")
    try:
        if enter != "":
            raise ValueError
        else:
            with open ("wordlist.txt", "r") as file:
                lines = file.readlines()

            secret = random.choice(lines)
            temp = secret.strip()
            for _ in range(1, 0, -1):
                print(f"\r{temp}", end="")
                time.sleep(3)
                print("\r     \n\n\nEnough Cheating :)")

            tries = 1
            correct = False
            while tries <= 6:
                ordinal_tries = p.ordinal(tries)
                print(ordinal_tries, end = " ")
                guess = get_word()
                lengthcheck = validate_word_length(guess)
                wordcheck = validate_word(guess, lines)

                while lengthcheck == False or wordcheck == False:

                    while lengthcheck == False:
                        guess = input("word must be 5 letters, try again: ")
                        lengthcheck = validate_word_length(guess)
                        if lengthcheck:
                            break

                    while wordcheck == False:
                        guess = input("not in wordlist, try again: ")
                        wordcheck = validate_word(guess, lines)
                        if wordcheck:
                            break




                results = guess_results(guess, secret)

                print(results)

                if results == "🟩🟩🟩🟩🟩":
                    print("Congratulations !!!")
                    correct = True
                    break

                tries += 1

            if tries > 6 and correct == False:
                print(f"\nthe word was: {secret}")
                print("better luck next time!\n")
    except ValueError:
        print("Wordle Closed")


def validate_word(guess, wordlist):
    if (guess + "\n") not in wordlist:
        return False
    else:
        return True



def validate_word_length(guess):
    if len(guess) != 5:
        return False
    else:
        return True



def guess_results(guess,secret):


    guesslist = list(guess)
    secretlist = list(secret)
    result = ["⬜","⬜","⬜","⬜","⬜"]

    for i in range(5):
        if guesslist[i] == secretlist[i]:
            secretlist[i] = "_"
            result[i] = "🟩"

    for i in range(5):
        if guesslist[i] in secretlist:
            result[i] = "🟨"
            for j in range(5):
                if guesslist[i] == secretlist[j]:
                    index = j

            secretlist.remove(guesslist[i])
            secretlist.insert(index, ".")


    result2 = "".join(result)

    return result2


def get_word():

    return input("guess: ").lower()




if __name__=="__main__":
    main()

#   🟨 ⬜ 🟩
