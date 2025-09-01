import tkinter as tk
import random

# Word categories with hints
word_categories = {
    "Animals": ["elephant", "giraffe", "kangaroo", "alligator", "zebra", "tiger", "lion", "monkey", "dolphin", "penguin"],
    "Fruits": ["apple", "banana", "mango", "strawberry", "pineapple", "grape", "watermelon", "orange", "papaya", "cherry"],
    "Countries": ["india", "canada", "brazil", "germany", "france", "japan", "australia", "egypt", "mexico", "italy"],
    "Objects": ["computer", "laptop", "keyboard", "internet", "bottle", "pencil", "notebook", "guitar", "camera", "chair"],
    "Random": ["python", "hangman", "challenge", "adventure", "holiday", "freedom", "science", "nature", "universe", "galaxy"]
}

# ASCII-like stages but simplified for GUI
hangman_stages = [
    "------\n|    |\n|\n|\n|\n|\n--------",
    "------\n|    |\n|    O\n|\n|\n|\n--------",
    "------\n|    |\n|    O\n|    |\n|\n|\n--------",
    "------\n|    |\n|    O\n|   /|\n|\n|\n--------",
    "------\n|    |\n|    O\n|   /|\\\n|\n|\n--------",
    "------\n|    |\n|    O\n|   /|\\\n|   /\n|\n--------",
    "------\n|    |\n|    O\n|   /|\\\n|   / \\\n|\n--------"
]

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Game 🪢")
        self.word = ""
        self.category = ""
        self.guessed = []
        self.wrong_guesses = []
        self.attempts = len(hangman_stages) - 1

        # UI Elements
        self.hint_label = tk.Label(root, text="Click 'New Game' to start", font=("Arial", 14))
        self.hint_label.pack(pady=10)

        self.hangman_label = tk.Label(root, text="", font=("Courier", 14), justify="left")
        self.hangman_label.pack()

        self.word_label = tk.Label(root, text="", font=("Arial", 18))
        self.word_label.pack(pady=10)

        self.wrong_label = tk.Label(root, text="Wrong guesses: None", font=("Arial", 12), fg="red")
        self.wrong_label.pack(pady=5)

        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=5)

        self.guess_button = tk.Button(root, text="Guess", command=self.make_guess, font=("Arial", 12))
        self.guess_button.pack(pady=5)

        self.new_game_button = tk.Button(root, text="New Game", command=self.start_new_game, font=("Arial", 12), bg="lightblue")
        self.new_game_button.pack(pady=10)

        self.message_label = tk.Label(root, text="", font=("Arial", 14), fg="green")
        self.message_label.pack(pady=5)

    def start_new_game(self):
        self.category = random.choice(list(word_categories.keys()))
        self.word = random.choice(word_categories[self.category])
        self.guessed = ["_"] * len(self.word)
        self.wrong_guesses = []
        self.attempts = len(hangman_stages) - 1

        self.hint_label.config(text=f"💡 Hint: {self.category}")
        self.hangman_label.config(text=hangman_stages[0])
        self.word_label.config(text=" ".join(self.guessed))
        self.wrong_label.config(text="Wrong guesses: None")
        self.message_label.config(text="")

    def make_guess(self):
        guess = self.entry.get().lower()
        self.entry.delete(0, tk.END)

        if not guess.isalpha() or len(guess) != 1:
            self.message_label.config(text="⚠️ Enter a single letter!", fg="orange")
            return

        if guess in self.guessed or guess in self.wrong_guesses:
            self.message_label.config(text="⚠️ Already guessed!", fg="orange")
            return

        if guess in self.word:
            self.message_label.config(text="✅ Good guess!", fg="green")
            for i, letter in enumerate(self.word):
                if letter == guess:
                    self.guessed[i] = guess
        else:
            self.wrong_guesses.append(guess)
            self.attempts -= 1
            self.message_label.config(text=f"❌ Wrong guess! Attempts left: {self.attempts}", fg="red")

        self.word_label.config(text=" ".join(self.guessed))
        self.wrong_label.config(text=f"Wrong guesses: {', '.join(self.wrong_guesses) if self.wrong_guesses else 'None'}")
        self.hangman_label.config(text=hangman_stages[len(hangman_stages) - 1 - self.attempts])

        # Check win/lose
        if "_" not in self.guessed:
            self.message_label.config(text=f"🎉 You won! The word was {self.word}", fg="blue")
        elif self.attempts == 0:
            self.message_label.config(text=f"😢 Game Over! The word was {self.word}", fg="red")
            self.word_label.config(text=self.word)


if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
