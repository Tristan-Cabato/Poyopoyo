import os

Folders = ["Red", "Pink", "Yellow", "Orange", "Brown", "Peach", "Green", "Teal", "Colorless", "Dark", "Green", "Blue", "SkyBlue", "Purple", "Black", "Gray", "White"]

directory = os.path.dirname(os.path.abspath(__file__)) + "\\Things generated while testing"

for folder in Folders:
    os.makedirs(directory + "\\" + folder, exist_ok=True)
    