import random
choosenWord = random.choice(['apple', 'chair', 'table', 'house', 'water'])
showGuess = ['_'] * len(choosenWord)
print(choosenWord)

def hangmanGame():
    totalGuess = 6
    while totalGuess > 0 and '_' in showGuess:
        userGuess = input('Enter a letter you guess: ')
        if userGuess in choosenWord:
            for i in range(len(choosenWord)):
                if choosenWord[i] ==  userGuess:
                    showGuess[i] = userGuess
                    print("Current word:", ''.join(showGuess))
        else:
          totalGuess -= 1
          print(f'Wrong guess! You have {totalGuess} chances left')
    
    if '_' not in showGuess:
      print("Congratulations! You guessed the word:", ''.join(showGuess))
    elif totalGuess == 0:
      print('Game Over! The word was:', choosenWord)

hangmanGame()            