import tkinter as tk
from tkinter import scrolledtext
import difflib

def highlight_differences():
    ref_text = ref_input.get("1.0", tk.END).strip()
    test_text = test_input.get("1.0", tk.END).strip()

    diff = difflib.ndiff(ref_text, test_text)

    # Clear previous highlights
    result_text.config(state=tk.NORMAL)
    result_text.delete("1.0", tk.END)

    # Insert and highlight differences
    for token in diff:
        if token.startswith(" "):  # No change
            result_text.insert(tk.END, token[2:], "normal")
        elif token.startswith("-"):  # Removed in test text
            result_text.insert(tk.END, token[2:], "removed")
        elif token.startswith("+"):  # Added in test text
            result_text.insert(tk.END, token[2:], "added")

    result_text.config(state=tk.DISABLED)

# GUI Setup
root = tk.Tk()
root.title("Philosophy")

# Reference Text Input
tk.Label(root, text="Reference Text").pack()
ref_input = scrolledtext.ScrolledText(root, height=3)
ref_input.pack()

# Test Text Input
tk.Label(root, text="Your Text").pack()
test_input = scrolledtext.ScrolledText(root, height=3)
test_input.pack()

# Compare Button
compare_button = tk.Button(root, text="Compare", command=highlight_differences)
compare_button.pack()

# Output Area
tk.Label(root, text="Differences").pack()
result_text = scrolledtext.ScrolledText(root, height=3)
result_text.pack()

# Text Styling
result_text.tag_configure("added", foreground="green")
result_text.tag_configure("removed", foreground="red")
result_text.tag_configure("normal", foreground="black")

root.mainloop()
