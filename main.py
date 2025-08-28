import random

#Setup
words = ["apple", "banana", "cherry", "mercury", "birthday", "hangover", "cherish", "autobots", "patriot", "dinosaur"]
chosen_word = list(random.choice(words))
counter = 0
guessed = False

#restarting the game
def restart():
    global chosen_word
    chosen_word = list(random.choice(words))
    global guessed
    guessed = False
    global outcome
    outcome = []
    for x in chosen_word:
        outcome.append("_")

#______
outcome = []
for x in chosen_word:
    outcome.append("_")

#While the player didnt guess the word, play
while(guessed != True):
    if ("".join(outcome) == "".join(chosen_word)):
        guessed = True
        print(f"You won! The word was {"".join(chosen_word)} and it took you {counter + 1} guesses.")
        play_again = input("Do you want to play again? (y/n): ")
        if (play_again == "y"):
            restart()
            counter = 0
    guess = input("Guess a letter: ")
    for index,letter in enumerate(chosen_word):
        if letter == guess:
           outcome[index] = letter
    if(guessed == False):
        counter += 1
        print(outcome )
        print(f"guesses: {counter}")
