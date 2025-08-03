from FileHelper import FileHelper
from FrontEnd import CLIStyle
from Games import *
from Account import *
import time

def main():
    FileHelper.directory_checking()
    account = LoginSystem.AccountCreation()
    
    if account is not None:
        choice = CLIStyle.showMainMenu(account)
        while choice != 3:
            match choice:
                case 1:
                    showGameSelector(account)
                case 2:
                    TopUpSystem(account).TopUp()
                case 3:
                    print("Thank you for playing! Goodbye!")
                    time.sleep(2)
                    break
    else:
        print("An error occurred during login or the user chose not to. Exiting...")
        time.sleep(2)

if __name__ == "__main__":
    main()
    
def showGameSelector(account):
    options = [
        "Hangman",
        "Rock Paper Scissors",
        "Roulette",
        "Ride The Bus",
        "Exit"
    ]
    choice = CLIStyle.showMenu("Game Selection", options)
    if choice == 1:
        game = Games.Hangman(account)
        game.play()
    elif choice == 2:
        game = Games.RockPaperScissors(account)
        game.play()
    elif choice == 3:
        game = Games.Roulette(account)
        game.play()
    elif choice == 4:
        game = Games.RideTheBus(account)
        game.play()
    elif choice == 5:
        print("Returning to Main Menu...")
        time.sleep(2)

# ---------------- Main Process Supposedly ----------------------- #

FileHelper.directory_checking()
account = Account(LoginSystem.AccountCreation())

if account is not None:
    choice = CLIStyle.showMainMenu(account)
    while choice != 3:
        match (choice):
            case 1:
                showGameSelector(account)
            case 2:
                TopUpSystem(account).TopUp()
            case 3:
                print("Thank you for playing! Goodbye!")
                time.sleep(2)
                break
else:
    print("An Error occured during Login or the user chose not to. Exiting...")
    time.sleep(2)