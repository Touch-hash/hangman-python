# Problem Set 2, hangman.py
# Name:
# Collaborators:
# Time spent:

import random
import string



# -----------------------------------
# HELPER CODE
# -----------------------------------

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    returns: list, a list of valid words. Words are strings of lowercase letters.

    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)

    returns: a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------
# END OF HELPER CODE
# -----------------------------------


# Load the list of words to be accessed from anywhere in the program
wordlist = load_words()
choose_word(wordlist)

def has_player_won(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: boolean, True if all the letters of secret_word are in letters_guessed,
        False otherwise
    """

    is_player_win=False
    index=0
    secret_list=list(secret_word.lower())
    guess_list=list(letters_guessed.lower())
    
    for secret_letter in secret_list:
        if index > 0 and is_player_win==False:
           break
        index+=1
        for guess in guess_list:
            if secret_letter == guess:
              is_player_win=True
              break
            else:
                is_player_win=False
       
    return is_player_win
    
def get_word_progress(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters and asterisks (*) that represents
        which letters in secret_word have not been guessed so far
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    secret_list=list(secret_word.lower())
    guess_list=list(letters_guessed.lower())
    screan=list("*"*len(secret_list))
   
    for l in range(len(secret_list)):
        for guess in guess_list:
            if guess == secret_list[l]:

                if l >0:
                    screan=list(screan)
                screan[l]=secret_list[l]
                screan="".join(screan)
        
    return "".join(screan)
    

def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters that represents which
      letters have not yet been guessed. The letters should be returned in
      alphabetical order
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    letters_list=list(set(letters_guessed))
    all_letters=list(string.ascii_lowercase)
    for letter in letters_list:
        all_letters.remove(letter)
    return "".join(all_letters)

def hangman(secret_word):
    """
    secret_word: string, the secret word to guess.
    with_help: boolean, this enables help functionality if true.

    Starts up an interactive game of Hangman.

    * At the start of the game, let the user know how many
      letters the secret_word contains and how many guesses they start with.

    * The user should start with 10 guesses.

    * Before each round, you should display to the user how many guesses
      they have left and the letters that the user has not yet guessed.

    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a single letter (or help character '!'
      for with_help functionality)

    * If the user inputs an incorrect consonant, then the user loses ONE guess,
      while if the user inputs an incorrect vowel (a, e, i, o, u),
      then the user loses TWO guesses.

    * The user should receive feedback immediately after each guess
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the
      partially guessed word so far.

    -----------------------------------
    with_help functionality
    -----------------------------------
    * If the guess is the symbol !, you should reveal to the user one of the
      letters missing from the word at the cost of 3 guesses. If the user does
      not have 3 guesses remaining, print a warning message. Otherwise, add
      this letter to their guessed word and continue playing normally.

    Follows the other limitations detailed in the problem write-up.
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    letters_guessed=""
    print("Welcome to Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long.")
    print("-"*12)
    print(secret_word)
    numberOfChance=10
    while  numberOfChance > 0 :
      available_letters=get_available_letters(letters_guessed)
      print(f"Available letters:{available_letters}")  
      print(get_word_progress(secret_word, letters_guessed))
      print(f"You have {numberOfChance} guesses left.")
      print("-"*12)  
      if has_player_won(secret_word, letters_guessed):
          break
      guess =input("enter your guess:").lower()
      if validation_input(guess,available_letters):
        letters_guessed+=guess
      else:
        print("please enter one Letter")
        continue
 
      value=letter_wrong(secret_word,guess)
      if value[0] and value[1]:
        numberOfChance-=2
      elif value[0] == True and value[1]==False:
        numberOfChance-=1
       
    if has_player_won(secret_word, letters_guessed):
        return "you win!!"
    else:
        return "you lose!!!!!!!"
    
    
def letter_wrong(secret_word,guess):
    ltter_is_wrong=False
    for letter in secret_word:
        if letter != guess:
            ltter_is_wrong= True
            
        else:
            ltter_is_wrong= False
            break
    letter_is_vowelle=False
    vowelles="aeiou"
    if ltter_is_wrong:
        for vowelle in vowelles:
            if vowelle == guess.lower():
                letter_is_vowelle=True
                break
    return ltter_is_wrong,letter_is_vowelle



def validation_input(guess,available_letters):
      is_used=False
      if guess not in available_letters:
          is_used=True
    
      is_digit=guess.isalpha()  
      if is_used:
          print("this Letter is already used")
          return False
      if len(guess) == 1 and is_digit:
        return True
      else:
        return False
        


print(hangman(choose_word(wordlist)))


# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the lines to test

if __name__ == "__main__":
    # To test your game, uncomment the following three lines.

    # secret_word = choose_word(wordlist)
    # with_help = False
    # hangman(secret_word, with_help)

    # After you complete with_help functionality, change with_help to True
    # and try entering "!" as a guess!

    ###############

    # SUBMISSION INSTRUCTIONS
    # -----------------------
    # It doesn't matter if the lines above are commented in or not
    # when you submit your pset. However, please run ps2_student_tester.py
    # one more time before submitting to make sure all the tests pass.
    pass

"""
Loading word list from file...
55900 words loaded.





--------------




Please guess a letter: a
Good guess: *a**

--------------
You have 10 guesses left.

Available letters: bcdefghijklmnopqrstuvwxyz

Please guess a letter: b
Oops! That letter is not in my word: *a**

--------------
You have 9 guesses left.

Available letters: cdefghijklmnopqrstuvwxyz

Please guess a letter: 2
Oops! That is not a valid letter. Please input a letter from the alphabet: *a**

--------------
You have 9 guesses left.

Available letters: cdefghijklmnopqrstuvwxyz

Please guess a letter: foo
Oops! That is not a valid letter. Please input a letter from the alphabet: *a**

--------------
You have 9 guesses left.

Available letters: cdefghijklmnopqrstuvwxyz

Please guess a letter: +
Oops! That is not a valid letter. Please input a letter from the alphabet: *a**
"""