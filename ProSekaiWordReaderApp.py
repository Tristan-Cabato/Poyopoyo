import tkinter as tk
from tkinter import scrolledtext, messagebox
import re

def detect_words():
    paragraph = input_text.get("1.0", tk.END).strip()
    words_to_detect = ["ream", "tit", "lesbian", "lezbian", "gay", "tar", "chu", "nig", "spicy", "rap", "ass", "fuck", "shit", "butt", "sex", "porn", "bitch"]
    
    normalized_paragraph = re.sub(r"[^\w\s]", "", paragraph.lower())
    normalized_paragraph = normalized_paragraph.replace(" ", "")
    detected = []

    for word in words_to_detect:
        if word in normalized_paragraph:
            matches = re.finditer(word, normalized_paragraph)
            for match in matches:
                detected.append((match.start(), word))
    detected.sort()
    detected_order = [word for _, word in detected]
    
    if detected_order:
        output_text.set("Words detected in order: " + ", ".join(detected_order))
    else:
        output_text.set("No words detected.")

root = tk.Tk()
root.title("Word Detection Tool")

tk.Label(root, text="Enter Paragraph:").pack(anchor="w", padx=10, pady=5)
input_text = scrolledtext.ScrolledText(root, width=50, height=10, wrap=tk.WORD)
input_text.pack(padx=10, pady=5)

detect_button = tk.Button(root, text="Detect Words", command=detect_words)
detect_button.pack(pady=10)

output_text = tk.StringVar()
output_label = tk.Label(root, textvariable=output_text, wraplength=400, justify="left")
output_label.pack(padx=10, pady=5)

root.mainloop()
