import random

words = ["apple", "banana", "orange", "grapes", "mango"]


word = random.choice(words)


guessed_letters = []


attempts = 6

print("🎮 Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.\n")

while attempts > 0:
    display_word = ""

    
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())

    
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word!")
        break

    guess = input("Enter a letter: ").lower()

    
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single alphabet.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}\n")
    else:
        print("✅ Correct guess!\n")


if attempts == 0:
    print("💀 Game Over! The word was:", word)
