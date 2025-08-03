import os
import random
import time
from datetime import datetime

now = datetime.now()
formatted_date = now.strftime("%m-%d-%Y (%H:%M)")

# Front-End

class CLIStyle:
    @staticmethod
    def pause():
        input("\nPress Enter to continue...")
    
    @staticmethod
    def clearScreen():
        os.system('cls')
    
    @staticmethod
    def header(title):
        width = 50
        border = "=" * width
        print(border)
        print(title.center(width))
        print(border)
    
    @staticmethod
    def showMenu(title, options):
        CLIStyle.header(title)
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
    
    @staticmethod
    def showMainMenu(account):
        CLIStyle.clearScreen()
        CLIStyle.header(f"Welcome, {account.get_username()}")
        
        options = [
            "Play Game",
            "Top Up / Exchange",
            "Logout"
        ]
        return CLIStyle.showMenu("Main Menu", options)

# File Helper

class FileHelper:
    BaseDirectory = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Accounts')
    userDataDirectory = os.path.join(BaseDirectory, 'UserData')
    
    @classmethod
    def directory_checking(cls):
        if not os.path.exists(cls.BaseDirectory):
            os.makedirs(cls.BaseDirectory, exist_ok=True)
        if not os.path.exists(cls.userDataDirectory):
            os.makedirs(cls.userDataDirectory, exist_ok=True)
    
    @classmethod
    def manage_accounts(cls, new_username=None, password=None):
        accounts_file = os.path.join(cls.BaseDirectory, 'accounts.txt')
        usernames = []
        
        # Read existing usernames
        if os.path.exists(accounts_file):
            with open(accounts_file, 'r') as reader:
                usernames = [line.strip() for line in reader]
        
        # Add new username if provided
        if new_username and new_username not in usernames:
            usernames.append(new_username)
            
            # Create user directory
            user_dir = os.path.join(cls.userDataDirectory, new_username)
            os.makedirs(user_dir, exist_ok=True)
            
            # Create user info file
            user_info_file = os.path.join(user_dir, f'{new_username}_info.txt')
            with open(user_info_file, 'w') as writer:
                writer.write(f"Username: {new_username}\n")
                writer.write(f"Password: {password}\n")
                writer.write("Balance: 0\n")
                writer.write("Tokens: 10\n")
                writer.write("Tickets: 0\n")
        
        # Write updated usernames
        with open(accounts_file, 'w') as writer:
            for username in usernames:
                writer.write(f"{username}\n")
        
        return usernames
    
    @classmethod
    def userExists(cls, username):
        return username in cls.manage_accounts()
    
    @classmethod
    def readFile(cls, username):
        try:
            with open(os.path.join(cls.userDataDirectory, username, f'{username}_info.txt'), 'r') as reader:
                lines = reader.readlines()
                password = next((line.split(': ')[1].strip() for line in lines if line.startswith('Password: ')), '')
                balance = float(next((line.split(': ')[1].strip() for line in lines if line.startswith('Balance: ')), 0))
                tokens = int(next((line.split(': ')[1].strip() for line in lines if line.startswith('Tokens: ')), 10))
                tickets = int(next((line.split(': ')[1].strip() for line in lines if line.startswith('Tickets: ')), 0))
                
                account = Account(username, password)
                account.set_balance(balance)
                account.set_tokens(tokens)
                account.set_tickets(tickets)
                return account
        except FileNotFoundError:
            return None
        except Exception as e:
            print(f"Error reading user file: {e}")
            return None
    
    @classmethod
    def saveUserInfo(cls, account):
        username = account.get_username()
        user_dir = os.path.join(cls.userDataDirectory, username)
        os.makedirs(user_dir, exist_ok=True)
        
        with open(os.path.join(user_dir, f'{username}_info.txt'), 'w') as writer:
            writer.write(f"""
            Username: {account.get_username()}
            Password: {account.get_password()}
            ----------------
            Balance: {account.get_balance()}
            Tokens: {account.get_tokens()}
            Tickets: {account.get_tickets()}
            ----------------
            """)
        
        # Create transaction and game history files if they don't exist
        transaction_file = os.path.join(user_dir, f'{username}_transactions.txt')
        game_history_file = os.path.join(user_dir, f'{username}_gameHistory.txt')
        
        if not os.path.exists(transaction_file):
            with open(transaction_file, 'w') as writer:
                writer.write("Transactions:\n")
        
        if not os.path.exists(game_history_file):
            with open(game_history_file, 'w') as writer:
                writer.write("Game History:\n")
    
    @classmethod
    def saveTransaction(cls, account, transaction):
        with open(os.path.join(cls.userDataDirectory, account.get_username(), f'{account.get_username()}_transactions.txt'), 'a') as writer:
            writer.write(f"{transaction}\n")
    
    @classmethod
    def saveGameHistory(cls, account, gameLog):
        with open(os.path.join(cls.userDataDirectory, account.get_username(), f'{account.get_username()}_gameHistory.txt'), 'a') as writer:
            writer.write(f"{gameLog}\n")


# Account

class Account:
    def __init__(self, username, password):
        self.__username = username
        self.__password = password
        self.__balance = 0.0
        self.__tokens = 10
        self.__tickets = 0
        self.__currentGame = None
    
    def get_username(self):
        return self.__username
    
    def get_password(self):
        return self.__password
    
    def checkPassword(self, password):
        return self.__password == password
    
    def get_balance(self):
        return self.__balance
    
    def set_balance(self, amount):
        self.__balance += amount
    
    def add_balance(self, amount):
        self.__balance += round(amount, 2)
    
    def get_tokens(self):
        return self.__tokens
    
    def set_tokens(self, amount):
        self.__tokens += amount
    
    def add_tokens(self, amount):
        self.__tokens += amount
    
    def spend_tokens(self, amount):
        if self.__tokens >= amount:
            self.__tokens -= amount
            return True
        return False
    
    def get_tickets(self):
        return self.__tickets
    
    def set_tickets(self, amount):
        self.__tickets += amount
    
    def add_tickets(self, amount):
        self.__tickets += amount
    
    def spend_tickets(self, amount):
        if self.__tickets >= amount:
            self.__tickets -= amount
            return True
        return False

class LoginSystem:
    @classmethod
    def AccountCreation(cls):
        while True:
            choice = input("""
            1.) Login
            2.) Register
            3.) Exit

            Type in using the number
            """)
            
            match choice:
                case '1':
                    return cls.login()
                case '2':
                    return cls.register()
                case '3':
                    break
                case _:
                    print("Invalid choice. Please try again.")
        return None
    
    @classmethod
    def login(cls):
        while True:
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            if not FileHelper.userExists(username):
                print("User does not exist. Try again or register")
                return None
            else:
                account = FileHelper.readFile(username)
                if account is None:
                    print("User does not exist. Try again or register")
                    return None
                if account.checkPassword(password):
                    return account
                else:
                    print("Incorrect password. Try again")
                    return None
    
    @classmethod
    def register(cls):
        while True:
            username = input("Enter your username: ")
            if username.strip() == "":
                print("Username cannot be empty. Try again")
                return None
            elif FileHelper.userExists(username):
                print("User already exists. Try again or login")
                return None
            else:
                break
        
        while True:
            password = input("Enter your password: ")
            confirmPassword = input("Confirm your password: ")
            if confirmPassword.strip() == "":
                print("Confirm password cannot be empty. Try again")
                return None
            if password == confirmPassword:
                FileHelper.manage_accounts(username, password)
                break
            else:
                print("Passwords do not match. Try again")
        
        loginOrNot = input("Do you want to login? (Y/N)").upper()
        if loginOrNot == 'Y':
            return cls.login()
        else:
            return None

class TopUpSystem:
    def __init__(self, account):
        self.account = account
    
    def TopUp(self):
        choice = input("""
        1.) Top Up
        2.) Exchange Tickets
        3.) Exit
        """)
        
        balanceChange = 0
        tokenChange = 0
        ticketChange = 0
        
        match choice:
            case '1':
                purchase = float(input("""
                                 [Top Up via Balance]
                                 10 Balance = 1 Token
                                 
                                 Input your purchase in pesos amount
                                 """))
                tokenChange = int(purchase // 10)
                balanceChange = purchase % 10
                
                self.account.add_tokens(tokenChange)
                self.account.add_balance(balanceChange)
                FileHelper.saveUserInfo(self.account)
            
            case '2':
                purchase = int(input("""
                                 [Exchange Tickets]
                                 10 Tickets = 1 Token
                                 
                                 Input your purchase in tickets amount
                                 """))
                
                if self.account.get_tickets() >= purchase:
                    tokenChange = purchase // 10
                    ticketChange = purchase % 10
                    
                    self.account.add_tokens(tokenChange)
                    self.account.spend_tickets(purchase)
                    FileHelper.saveUserInfo(self.account)
                else:
                    print("Not enough tickets")
                    return self.TopUp()
            
            case '3':
                return
            
            case _:
                print("Invalid choice. Please try again.")
                return self.TopUp()
        
        transactionLog = f"[{formatted_date}] Balance: {self.account.get_balance():.2f} (+{balanceChange:.2f}) | Tokens: {self.account.get_tokens()} (+{tokenChange})"
        FileHelper.saveTransaction(self.account, transactionLog)
        CLIStyle.pause()

class GameHistory:
    @staticmethod
    def gameLog(account, gameName, victoryStatus, tickets):
        textLog = f"[{formatted_date}] {'Won' if victoryStatus else 'Lost'} at {gameName}. {f'Earned {tickets} tickets' if victoryStatus else 'Earned no tickets'}"
        FileHelper.saveGameHistory(account, textLog)
        CLIStyle.pause()

class Game:
    def __init__(self, player):
        self.player = player
        self._name = ""
        self._victoryStatus = False
        self._ticketsWon = 0
    
    def getName(self):
        return self._name
    
    def getVictoryStatus(self):
        return self._victoryStatus
    
    def getTicketsWon(self):
        return self._ticketsWon
    
    def start(self):
        if self.player.spend_tokens(1):
            return self.play()
        else:
            print("Not enough tokens")
            return None
    
    def reward(self, ticketsWon):
        print(f"Congrats! You won {ticketsWon} tickets!")
        self.player.add_tickets(ticketsWon)
        GameHistory.gameLog(self.player, self._name, True, ticketsWon)
        FileHelper.saveUserInfo(self.player)  # Save user info after adding tickets
    
class Hangman(Game):
    words = ["java", "hangman", "programming", "challenge", "computer science", "project", "Tristan James Mendez Cabato", "Alejandro", "Samantha"]
    
    def __init__(self, player):
        super().__init__(player)
        self._name = "Hangman"
    
    def play(self):
        # Choose a random word
        randomizedWord = random.choice(self.words).upper()
        
        # Initialize game state
        guessedWord = ['_' for _ in range(len(randomizedWord))]
        guessedLetters = []
        attempts = 6
        
        # Run the game
        result = self._playTurn(randomizedWord, guessedWord, guessedLetters, attempts)
        
        # Return game result
        return result
    
    def _playTurn(self, randomizedWord, guessedWord, guessedLetters, attempts):
        while attempts > 0:
            # Check if word is completely guessed
            if ''.join(guessedWord) == randomizedWord:
                print(f"""--- You Won ---
                You guessed the word: {randomizedWord}
                """)
                self.reward(40)
                CLIStyle.pause()
                return True
            
            # Display current game state
            print(f"""
            Current Word: {' '.join(guessedWord).replace('', ' ').strip()}
            Guessed Letters: {', '.join(guessedLetters)}
            Attempts Left: {attempts}
            """)
            
            # Get letter input
            guessLetter = input("Guess a letter: ").upper()
            
            # Validate input
            if len(guessLetter) != 1 or not guessLetter.isalpha():
                print("Invalid input. Please try again.")
                continue
            
            # Check if letter was already guessed
            if guessLetter in guessedLetters:
                print("You already guessed that letter. Please try again.")
                continue
            
            # Add letter to guessed letters
            guessedLetters.append(guessLetter)
            
            # Check if letter is in the word
            found = False
            for i in range(len(randomizedWord)):
                if randomizedWord[i].upper() == guessLetter:
                    guessedWord[i] = guessLetter
                    found = True
            
            # Provide feedback
            if found:
                print("Good guess!")
            else:
                print("Wrong guess!")
                attempts -= 1
        
        # Game over if no attempts left
        if attempts == 0:
            print(f"""--- Game Over ---
            You ran out of lives! The word was: {randomizedWord}
            """)
            GameHistory.gameLog(self.player, self._name, False, 0)
            CLIStyle.pause()
            return False
        
        return False

class RockPaperScissors(Game):
    def __init__(self, player):
        super().__init__(player)
        self._name = "Rock Paper Scissors"
    
    def play(self):
        computerMove = random.choice(self.computerMoves)
        
        while True:
            playerMove = input("""
                           Please enter your move
                           [r] "Rock"
                           [p] "Paper"
                           [s] "Scissors"
                           """).lower()
            if playerMove not in ['r', 'p', 's']:
                print("Invalid input. Please try again.")
                continue
            else:
                break
        
        playerMove = {'r': 'Rock', 'p': 'Paper', 's': 'Scissors'}[playerMove]
        
        print(f"Player: {playerMove}")
        print(f"Computer: {computerMove}")
        
        if playerMove == computerMove:
            print("It's a Tie! Get half the points")
            self.reward(5)
        else:
            playerWins = (
                (playerMove == 'Rock' and computerMove == 'Scissors') or
                (playerMove == 'Paper' and computerMove == 'Rock') or
                (playerMove == 'Scissors' and computerMove == 'Paper')
            )
            
            if playerWins:
                self.reward(10)
            else:
                print("You lose!")
                GameHistory.gameLog(self.player, self._name, False, 0)
        
        CLIStyle.pause()

class Roulette(Game):
    def __init__(self, player):
        super().__init__(player)
        self._name = "Roulette"
    
    def play(self):
        randomNum = random.randint(0, 36)
        
        while True:
            guess = input("Guess a number between 0-36: ")
            try:
                guess = int(guess)
                if 0 <= guess <= 36:
                    break
                else:
                    print("Invalid input. Please try again.")
            except ValueError:
                print("Please enter a valid number.")
        
        print(f"The wheel spins and lands on... {randomNum}")
        
        if guess == randomNum:
            self.reward(30)
        else:
            print("Sorry, you lost this round.")
            GameHistory.gameLog(self.player, self._name, False, 0)
        
        CLIStyle.pause()

class RideTheBus(Game):
    def __init__(self, player):
        super().__init__(player)
        self._name = "Ride The Bus"
    
    def play(self):
        suitsDefinition = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        valueDefinition = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
        
        cards = []
        for _ in range(4):
            cards.append({
                'value': random.choice(valueDefinition),
                'suit': random.choice(suitsDefinition)
            })
        
        # Round 1: Red or Black
        guess = input("Is the card red or black? (R/B)").upper()
        if (guess == 'R' and cards[0]['suit'] in ['Hearts', 'Diamonds']) or \
           (guess == 'B' and cards[0]['suit'] in ['Clubs', 'Spades']):
            print(f"Correct! The card was {cards[0]['value']} of {cards[0]['suit']}")
        else:
            print(f"Wrong! The card was {cards[0]['value']} of {cards[0]['suit']}. Better luck next time!")
            GameHistory.gameLog(self.player, self._name, False, 0)
            CLIStyle.pause()
            return
        
        # Round 2: Higher or Lower
        guess = input(f"Is the card higher or lower than {cards[0]['value']} of {cards[0]['suit']}? (H/L)").upper()
        
        # Simplified comparison for demonstration
        value_order = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
        
        if (guess == 'H' and value_order.index(cards[1]['value']) > value_order.index(cards[0]['value'])) or \
           (guess == 'L' and value_order.index(cards[1]['value']) < value_order.index(cards[0]['value'])):
            print(f"Correct! The card was {cards[1]['value']} of {cards[1]['suit']}")
            self.reward(20)
        else:
            print(f"Wrong! The card was {cards[1]['value']} of {cards[1]['suit']}. Better luck next time!")
            GameHistory.gameLog(self.player, self._name, False, 0)
        
        CLIStyle.pause()

def showGameSelector(account):
    while True:
        CLIStyle.clearScreen()
        print("="*50)
        print("Game Selection".center(50))
        print("="*50)
        print("1. Hangman")
        print("2. Rock Paper Scissors")
        print("3. Roulette")
        print("4. Ride The Bus")
        print("5. Return to Main Menu")
        
        choice = CLIStyle.showMenu("Game Selection", ["Hangman", "Rock Paper Scissors", "Roulette", "Ride The Bus", "Return to Main Menu"])
        
        if choice == 1:
            game = Hangman(account)
            game.play()
            CLIStyle.pause()
        elif choice == 2:
            game = RockPaperScissors(account)
            game.play()
            CLIStyle.pause()
        elif choice == 3:
            game = Roulette(account)
            game.play()
            CLIStyle.pause()
        elif choice == 4:
            game = RideTheBus(account)
            game.play()
            CLIStyle.pause()
        elif choice == 5:
            print("Returning to Main Menu...")
            time.sleep(2)
            break  # Break out of game selector loop
        
        # Optional: Add a pause between games to show results

def main():
    FileHelper.directory_checking()
    account = LoginSystem.AccountCreation()
    
    if account is not None:
        while True:
            choice = CLIStyle.showMainMenu(account)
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