import random
import tkinter as tk

randomized = []
stringOutput = ""
totalOutcome = 5

# Read file
with open("durisekers.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# Random selection
while len(randomized) < min(totalOutcome, len(lines)):
    random_line = random.choice(lines).strip()

    if random_line not in randomized:
        stringOutput += random_line + "\n"
        randomized.append(random_line)

root = tk.Tk()
root.title("Wheel of Names but I can't afford frontend")

output_text = tk.StringVar()
output_text.set("Uhhhh:\n\n" + stringOutput)

output_label = tk.Label(root, textvariable=output_text, wraplength=400)
output_label.pack(padx=150, pady=50)

root.mainloop()
