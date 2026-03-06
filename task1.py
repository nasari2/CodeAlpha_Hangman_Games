import random

# Step 1: Predefined list of words
word_list = ["python", "apple", "hangman", "program", "coding"]

# Step 2: Randomly choose a word
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

# Step 3: Initialize variables
display = ["_"] * word_length
lives = 6
guessed_letters = []

print("Welcome to Hangman!")
print("You have 6 lives. Try to guess the word.")
print(" ".join(display))

# Step 4: Game loop
while "_" in display and lives > 0:
    guess = input("Guess a letter: ").lower()
    
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue
    
    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try another letter.")
        continue
    
    guessed_letters.append(guess)
    
    if guess in chosen_word:
        # Reveal correct guessed letters
        for i in range(word_length):
            if chosen_word[i] == guess:
                display[i] = guess
        print("Correct! " + " ".join(display))
    else:
        lives -= 1
        print(f"Wrong! You have {lives} lives left.")
        print(" ".join(display))

# Step 5: End of game
if "_" not in display:
    print(f"Congratulations! You guessed the word: {chosen_word}")
else:
    print(f"Game Over! The word was: {chosen_word}")