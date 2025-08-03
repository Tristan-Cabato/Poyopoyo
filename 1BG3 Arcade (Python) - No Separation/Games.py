from Account import *
from FrontEnd import CLIStyle
from abc import ABC, abstractmethod
import random

class Game(ABC):
    _player = None
    _name = ""
    _victoryStatus = False
    _ticketsWon = 0
    
    def __init__(self, player):
        self.player = player
        
    def getName(self):
        return self._name
    def getVictoryStatus(self):
        return self._victoryStatus
    def getTicketsWon(self):
        return self._ticketsWon
    
    def start(self):
        if (player.spend_tokens(1)):
            return play()
        else:
            print("Not enough tokens")
            return None
    
    @abstractmethod
    def play(self):
        pass
    
    def reward(ticketsWon):
        print(f"Congrats! You won {ticketsWon} tickets!")
        player.add_tickets(ticketsWon)
        
    def logGameResult(player, gameName, victoryStatus, tickets):
        GameHistory.logGameResult(player, gameName, victoryStatus, tickets)
        
""" ========================== Actual Games =========================== """

class Hangman(Game):
    words = ["java", "hangman", "programming", "challenge", "computer science", "project", "Tristan James Mendez Cabato", "Alejandro", "Samantha"]
    
    def __init__(self, player):
        super().__init__(player)
        self._name = "Hangman"
        
    def play(self):
        randomizedWord = random.choice(words)
        guessedWord = ['_'] * len(randomizedWord)
        guessedLetters = []
        attempts = 6

        print("Guess the word!")
        playTurn(randomizedWord, guessedWord, guessedLetters, attempts)
    
    def playTurn(randomizedWord, guessedWord, guessedLetters, attempts):
        if attempts == 0:
            print(f"""--- Game Over ---
            You ran out of lives! The word was: {randomizedWord}
            """); logGameResult(player, name, False, 0)
            CLIStyle.pause()
            return
        if guessedWord == randomizedWord:
            print(f"""--- You Won ---
            You guessed the word: {randomizedWord}
            """)
            reward(40)
            logGameResult(player, name, True, 40)
            CLIStyle.pause()
            return
        
        print(f"""
        Current Word: {' '.join(guessedWord).replace('', ' ').strip()}
        Guessed Letters: {', '.join(guessedLetters)}
        Attempts Left: {attempts}
        """)
        
        guessLetter = input("Guess a letter: ").upper()
        if len(guessLetter) != 1 or not guessLetter.isalpha():
            print("Invalid input. Please try again.")
            return playTurn(randomizedWord, guessedWord, guessedLetters, attempts)
        if guessLetter in guessedLetters:
            print("You already guessed that letter. Please try again.")
            return playTurn(randomizedWord, guessedWord, guessedLetters, attempts)
        
        guessedLetters += guessLetter
        found = False
        
        for i in range(len(randomizedWord)):
            if randomizedWord[i] == guessLetter:
                guessedWord[i] = guessLetter
                found = True
        
        if found:
            print("Good guess!")
        else:
            print("Wrong guess!")
            attempts -= 1
        
        playTurn(randomizedWord, guessedWord, guessedLetters, attempts)

class RockPaperScissors:
    computerMoves = ['Rock', 'Paper', 'Scissors']
    
    def __init__(self, player):
        super().__init__(player)
        self._name = "Rock Paper Scissors"
    
    def play(self):
        computerMove = random.choice(computerMoves)
        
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
        if playerMove == 'r':
            playerMove = 'Rock'
        elif playerMove == 'p':
            playerMove = 'Paper'
        elif playerMove == 's':
            playerMove = 'Scissors'
        
        print(f"Player: {playerMove}")
        print(f"Computer: {computerMove}")
        
        if playerMove == computerMove:
            print("It's a Tie! Get half the points")
            reward(5)
            logGameResult(player, name, True, 5)
            CLIStyle.pause()
        else:
            playerWins = playerMove == 'Rock' and computerMove == 'Scissors' or playerMove == 'Paper' and computerMove == 'Rock' or            playerMove == 'Scissors' and computerMove == 'Paper'
            if playerWins:
                reward(10)
                logGameResult(player, name, True, 10)
            else:
                print("You lose!")
                logGameResult(player, name, False, 0)
        CLIStyle.pause()

class Roulette:
    def __init__(self, player):
        super().__init__(player)
        self._name = "Roulette"
    
    def play(self):
        randomNum = random.randint(0, 36)
        while True:
            guess = input("Guess a number between 0-36: ")
            if guess >= 0 and guess <= 36:
                break
            else:
                print("Invalid input. Please try again.")
        print(f"The wheel spins and lands on... {randomNum}")
        if int(guess) == randomNum:
            reward(30)
            logGameResult(player, name, True, 30)
        else:
            print("Sorry, you lost this round.")
            logGameResult(player, name, False, 0)
        CLIStyle.pause()

class RideTheBus:
    def __init__(self, player):
        super().__init__(player)
        self._name = "Ride The Bus"
    
    def play(self):
        suitsDefinition = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        valueDefinition = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
        cardValues = [0] * 4
        cardSuits = [0] * 4
        
        for i in range(4):
            cardValues[i] = random.choice(valueDefinition)
            cardSuits[i] = random.choice(suitsDefinition)
        
        # Round 1
        guess = input("Is the card red or black? (R/B)").upper()
        if guess == 'R' and cardSuits[0] in ['Hearts', 'Diamonds'] or guess == 'B' and cardSuits[0] in ['Clubs', 'Spades']:
            print(f"Correct! The card was {cardValues[0]} of {cardSuits[0]}")
        else:
            print(f"Wrong! The card was {cardValues[0]} of {cardSuits[0]}. Better luck next time!")
            logGameResult(player, name, False, 0)
            CLIStyle.pause()
            return
        
        # Round 2
        guess = input(f"Is the card higher or lower than {cardValues[0]} of {cardSuits[0]}? (H/L)").upper()
        if guess == 'H' and cardValues[1] > cardValues[0] or guess == 'L' and cardValues[1] < cardValues[0]:
            print(f"Correct! The card was {cardValues[1]} of {cardSuits[1]}")
        else:
            print(f"Wrong! The card was {cardValues[1]} of {cardSuits[1]}. Better luck next time!")
            logGameResult(player, name, False, 0)
            CLIStyle.pause()
            return
        
        # Round 3
        guess = input(f"Is the card inside or outside the range of {min(cardValues[0], cardValues[1])} and {max(cardValues[0], cardValues[1])}? (I/O)").upper()
        if guess == 'I' and cardValues[2] >= min(cardValues[0], cardValues[1]) and cardValues[2] <= max(cardValues[0], cardValues[1]) or guess == 'O' and cardValues[2] < min(cardValues[0], cardValues[1]) or cardValues[2] > max(cardValues[0], cardValues[1]):
            print(f"Correct! The card was {cardValues[2]} of {cardSuits[2]}")
        else:
            print(f"Wrong! The card was {cardValues[2]} of {cardSuits[2]}. Better luck next time!")
            logGameResult(player, name, False, 0)
            CLIStyle.pause()
            return
        
        # Round 4
        guess = input("Guess the suit of the card (Hearts/Diamonds/Clubs/Spades)").upper()
        if guess == cardSuits[3]:
            print(f"Correct! The card was {cardValues[3]} of {cardSuits[3]}")
        else:
            print(f"Wrong! The card was {cardValues[3]} of {cardSuits[3]}. Better luck next time!")
            logGameResult(player, name, False, 0)
            CLIStyle.pause()
            return
        
        reward(20)
        logGameResult(player, name, True, 20)
        CLIStyle.pause()