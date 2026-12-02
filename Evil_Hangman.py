lines = open("dictionary.txt","r", encoding="utf-8-sig").readlines()
words= []
for word in lines:
    words.append(word.strip())

print("Welcome to a game of Hangman!\nA childhood game we all know and love where you guess different letters in order to guess the chosen word.\nIn this game you will do the same thing, but this time you get to choose how long you want your word to be.\nYou get a total of 6 guesses, and at the end you'll be able to decide if you want to play another round.\nLet's play Hangman!")   
hangman = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

while True:
    length = int(input("\nEnter a number for the number of letters you want your word to be: "))

    pattern = ("-"*length)
    guesses = []
    wrongGuesses = 0
    maxWrongGuesses = 6


    chosenLen = []
    for chosenWord in words:
        if len(chosenWord) == length:
            chosenLen.append(chosenWord)
    print(hangman[wrongGuesses])    
    while wrongGuesses < maxWrongGuesses and "-" in pattern:
        letterGuessed = input("\nNow guess a letter: ").lower()
        if letterGuessed in guesses:
            print("\nYou already guessed that letter")
            continue 
        else:
            guesses.append(letterGuessed)


        families = {}

        for word in chosenLen:
            newPattern = ""
            for index, character in enumerate(word):
                if character == letterGuessed or pattern[index] != "-":
                    newPattern += character
                else:
                    newPattern += "-"
            if newPattern not in families:
                families[newPattern] = []
                
            families[newPattern].append(word)

        largestFamily = ""
        largestCount = 0
        for eachPattern in families:
            if len(families[eachPattern]) > largestCount:
                largestCount = len(families[eachPattern])
                largestFamily = eachPattern
        chosenLen = families[largestFamily]
        pattern = largestFamily


        if letterGuessed not in pattern:
            wrongGuesses += 1
            
        print(hangman[wrongGuesses])
    
        print("Wrong Guesses: ", wrongGuesses)
        print("Word: ", pattern)

    if "-" in pattern:
        print("\nSorry, you have lost the game of Hangman")
        print("The word was: ", chosenLen[0])

    else:
        print("Congratulations, you have won this game of Hangman")

    playAgain = input("\nDo you want to play again? (y/n): ").strip().lower()
    if playAgain != "y":
        break




