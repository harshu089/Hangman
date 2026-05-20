import random
from AllWords import words

word = random.choice(words)

guessed_letters = []
lives = 6

while lives > 0:
    guess = input("Guess a letter: ").lower()
    if guess == "quit":
        break
    guessed_letters.append(guess)
    word_complete = True
    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
            word_complete = False
    print()

    if guess not in word:
        lives -= 1
        print(f"Wrong guess ❌ Lives left: {lives}")
    if word_complete:
        print("Congratulations 🔥 You guessed the word!")
        break

if lives == 0:
    print(f"Game Over 💀 The word was: {word}")