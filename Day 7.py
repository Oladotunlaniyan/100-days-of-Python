import random

# Hangman Game
from hangman_words import world_list

chosen_word = random.choice(word_list)  # The computer chooses a random word

print(chosen_word)  # Shows the chosen word (remove this when playing)

guess = input("Guess a letter in the word: ").lower()

word_length = len(chosen_word)
placeholder = ""

for position in range(word_length):
    placeholder += "_"

game_over = False
correct_letters = []
if guess in correct_letters:
    print(f"You have already guessed {guess}")


lives = 6

while not game_over:

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)

        elif letter in correct_letters:
            display += letter

        else:
            display += "_"

    print(display)

    if guess not in chosen_word:
        lives -= 1
        print(f"Wrong guess! You have {lives} lives left.")

    if "_" not in display:
        game_over = True
        print("You win! 🎉")

    elif lives == 0:
        game_over = True
        print("You lose! Game over.")

    else:
        guess = input("Guess another letter: ").lower()
