from Account import *
import os

class CLIStyle:
    def pause():
        input("\nPress Enter to continue...")
    def clearScreen():
        os.system('cls')
    
    def header(title):
        width = 50
        border = "=" * width
        print(border)
        print(title.center(width))
        print(border)
        
    def showMenu(title, options):
        header(title)
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")
        while True:
            try:
                choice = int(input("Select an option: "))
                if 1 <= choice <= len(options):
                    return choice
                print("Invalid choice. Try again.")
            except ValueError:
                print("Please enter a number.")
    
    def showMainMenu(account):
        clearScreen()
        header(f"Welcome, {account.get_username()}")
        
        options = [
            "Play Game",
            "Top Up / Exchange",
            "Logout"
        ]
        return showMenu("Main Menu", options)