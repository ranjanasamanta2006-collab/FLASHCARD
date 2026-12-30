"""Flashcard Maker: paste notes, get flashcards."""
import random
import tkinter as tk
from tkinter import filedialog, messagebox

from flashcards import generate_flashcards, save_csv


class App:
    def __init__(self, root):
        self.cards, self.index, self.flipped = [], 0, False
        root.title("Flashcard Maker")

        tk.Label(root, text="Paste your notes below:").pack(pady=(10, 0))
        self.notes = tk.Text(root, width=70, height=10, wrap="word")
        self.notes.pack(padx=10, pady=5)
        tk.Button(root, text="Make Flashcards", command=self.generate).pack()

        self.card = tk.Label(root, text="Your cards appear here", width=50, height=7,
                             wraplength=420, relief="ridge", bg="white", fg="black",
                             font=("Arial", 14))
        self.card.pack(padx=10, pady=10)
        self.card.bind("<Button-1>", lambda event: self.flip())
        self.status = tk.Label(root, text="Click the card to flip it")
        self.status.pack()

        buttons = tk.Frame(root)
        buttons.pack(pady=10)
        for text, command in [("Previous", lambda: self.move(-1)), ("Flip", self.flip),
                              ("Next", lambda: self.move(1)), ("Shuffle", self.shuffle),
                              ("Save CSV", self.save)]:
            tk.Button(buttons, text=text, command=command).pack(side="left", padx=4)

    def show(self):
        if not self.cards:
            return
        question, answer = self.cards[self.index]
        self.card.config(text=answer if self.flipped else question,
                         bg="#e3f6e3" if self.flipped else "white")
        side = "Answer" if self.flipped else "Question"
        self.status.config(text=f"Card {self.index + 1} of {len(self.cards)} ({side})")

    def generate(self):
        cards = generate_flashcards(self.notes.get("1.0", "end"))
        if not cards:
            messagebox.showinfo("No cards", "Try lines like 'CPU: the brain of a computer'.")
            return
        self.cards, self.index, self.flipped = cards, 0, False
        self.show()

    def flip(self):
        self.flipped = not self.flipped
        self.show()

    def move(self, step):
        if self.cards:
            self.index = (self.index + step) % len(self.cards)
            self.flipped = False
            self.show()

    def shuffle(self):
        random.shuffle(self.cards)
        self.index, self.flipped = 0, False
        self.show()

    def save(self):
        if not self.cards:
            messagebox.showinfo("Nothing to save", "Make some flashcards first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV file", "*.csv")])
        if path:
            save_csv(self.cards, path)


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()