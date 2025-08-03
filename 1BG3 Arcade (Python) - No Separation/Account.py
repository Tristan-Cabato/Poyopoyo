from FileHelper import FileHelper
from datetime import datetime

now = datetime.now()
formatted_date = now.strftime("%m-%d-%Y (%H:%M)")

class Account:
    __username = ""
    __password = ""
    __balance = 0.0
    __tokens = 10
    __tickets = 0
    __currentGame = None
    def __init__(self, username, password):
        self.__username = username
        self.__password = password
        self.__balance = 0
        self.__tokens = 10
        self.__tickets = 0
    
    def setGame(self, game):
        self.__currentGame = game
    def get_username(self):
        return self.__username
    def get_password(self):
        return self.__password
    def checkPassword(self, password):
        return self.__password == password
    
    # Balance
    def get_balance(self):
        return self.__balance
    def set_balance(self, amount):
        self.__balance += amount
    def add_balance(self, amount):
        self.__balance += round(amount, 2)
    
    # Tokens
    def get_tokens(self):
        return self.__tokens
    def set_tokens(self, amount):
        self.__tokens += amount
    def add_tokens(self, amount):
        self.__tokens += amount
    def spend_tokens(self, amount):
        if tokens >= amount:
            self.__tokens -= amount
            return True
        else:
            return False
    
    # Tickets
    def get_tickets(self):
        return self.__tickets
    def set_tickets(self, amount):
        self.__tickets += amount
    def add_tickets(self, amount):
        self.__tickets += amount
    def spend_tickets(self, amount):
        if tickets >= amount:
            self.__tickets -= amount
            return True
        else:
            return False

class LoginSystem(Account):
    def __init__(self):
        super().__init__(self, username, password)
        pass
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
        pass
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
                if account.checkPassword(password):
                    return account
                else:
                    print("Incorrect password. Try again")
                    return None
        pass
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
                usernames = FileHelper.manage_accounts()
                usernames.append(username)
                FileHelper.manage_accounts(usernames)
                break
            else:
                print("Passwords do not match. Try again")
            
        loginOrNot = input("Do you want to login? (Y/N)").upper()
        if loginOrNot == 'Y':
            return login()
        else:
            return None
        pass
class TopUpSystem(Account):
    def TopUp():
        choice = input("""
        1.) Top Up
        2.) Exchange Tickets
        3.) Exit
        """)
        match choice:
            case '1':
                purchase = input("""
                                 [Top Up via Balance]
                                 10 Balance = 1 Token
                                 
                                 Input your purchase in pesos amount
                                 """)
                addTokens(purchase / 10)
                addBalance(purchase % 10)
                tokenChange, balanceChange = purchase // 10, purchase % 10
            case '2':
                purchase = input("""
                                 [Exchange Tickets]
                                 10 Tickets = 1 Token
                                 
                                 Input your purchase in tickets amount
                                 """)
                if exchangeTickets(purchase):
                    addTokens(purchase / 10)
                    addTickets(purchase % 10)
                    tokenChange, ticketChange = purchase // 10, purchase % 10
                else:
                    print("Not enough tickets")
                    TopUp()
            case '3':
                return
            case _:
                print("Invalid choice. Please try again.")
                TopUp()
        
        transactionLog = f"""
        [{formatted_date}] Balance: {get_balance():.2f} (+{balanceChange:.2f}) | Tokens: {get_tokens() (+{tokenChange})}
        """
        FileHelper.saveTransaction(self, transactionLog)
        CLIStyle.pause()
        pass
class GameHistory(Account):
    def gameLog(account, gameName, victoryStatus, tickets):
        textLog = f"""
        [{formatted_date}] {"Won" if victoryStatus else "Lost"} at {gameName}. {f"Earned {tickets} tickets" if victoryStatus else "Earned no tickets"} 
        """
        FileHelper.saveGameHistory(self, textLog)
        CLIStyle.pause()
        pass