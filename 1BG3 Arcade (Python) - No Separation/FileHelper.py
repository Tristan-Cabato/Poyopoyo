import os

class FileHelper:
    BaseDirectory = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Accounts')
    userDataDirectory = os.path.join(BaseDirectory, 'UserData')
    
    @classmethod
    def directory_checking(cls):
        if not os.path.exists(cls.BaseDirectory):
            os.makedirs(cls.BaseDirectory, exist_ok=True)
        if not os.path.exists(cls.userDataDirectory):
            os.makedirs(cls.userDataDirectory, exist_ok=True)
    def createSpecificUserDirectory(self, username):
        specificUserDirectory = os.path.join(userDataDirectory, username)
        os.makedirs(specificUserDirectory, exist_ok=True)
        
            
    # Master List
    def manage_accounts(self, new_username=None):
        with open(os.path.join(self.BaseDirectory, 'accounts.txt'), 'r') as reader:
            usernames = [line.strip() for line in reader] 
        if new_username and new_username not in usernames:
            usernames.append(new_username)
        with open(os.path.join(self.BaseDirectory, 'accounts.txt'), 'w') as writer:
            for username in usernames:
                writer.write(f"{username}\n")
        return usernames
    
    # User Checking
    def userExists(self, username):
        if username in self.manage_accounts():
            return True
        return False
    
    # Info Checking
    def readFile(self, username):
        password = ""
        balance = tokens = tickets = 0
        try:
            with open(os.path.join(self.userDataDirectory, username, f'{username}_info.txt'), 'r') as reader:
                for line in reader:
                    if line == "----------------":
                        continue
                    if line.startswith('Password: '):
                        password = line.split(': ')[1].strip()
                    elif line.startswith('Balance: '):
                        balance = float(line.split(': ')[1].strip())
                    elif line.startswith('Tokens: '):
                        tokens = int(line.split(': ')[1].strip())
                    elif line.startswith('Tickets: '):
                        tickets = int(line.split(': ')[1].strip())
            account = Account(username, password)
            account.set_balance(balance)
            account.set_tokens(tokens)
            account.set_tickets(tickets)
            return account
        except FileNotFoundError:
            return None
        except ValueError as e:
            print(f"Error parsing user data: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error reading user file: {e}")
            return None
        
    # File Writing
    def saveUserInfo(self, account):
        username = account.get_username()
        with open(os.path.join(self.userDataDirectory, username, f'{username}_info.txt'), 'w') as writer:
            writer.write(f"""
                         Username: {account.get_username()}
                         Password: {account.get_password()}
                         ----------------
                         Balance: {account.get_balance()}
                         Tokens: {account.get_tokens()}
                         Tickets: {account.get_tickets()}
                         ----------------
                         """)
            if not os.path.exists(self.userDataDirectory, username, f'{username}_transactions.txt'):
                with open(os.path.join(self.userDataDirectory, username, f'{username}_transactions.txt'), 'w') as writer:
                    writer.write("Transactions:\n")
            if not os.path.exists(self.userDataDirectory, username, f'{username}_gameHistory.txt'):
                with open(os.path.join(self.userDataDirectory, username, f'{username}_gameHistory.txt'), 'w') as writer:
                    writer.write("Game History:\n")
                    
    def saveTransaction(self, account, transaction):
        with open(os.path.join(self.userDataDirectory, account.get_username(), f'{account.get_username()}_transactions.txt'), 'a') as writer:
            writer.write(f"{transaction}\n")
    def saveGameHistory(self, account, gameLog):
        with open(os.path.join(self.userDataDirectory, account.get_username(), f'{account.get_username()}_gameHistory.txt'), 'a') as writer:
            writer.write(f"{gameLog}\n")