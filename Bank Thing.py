import os

balance = 1000

def deposit(amount):
  os.system('cls')
  global balance
  depo = int(input("How many would you want to deposit: "))
  balance += depo

def withdraw(amount):
  os.system('cls')
  global balance 
  draw = int(input("How many would you want to withdraw: "))
  if draw > balance:
    print("Too little balance, no operations changed")
  else: 
    balance -= draw 
    
while True:
  os.system('cls')
  print("Current Balance: ", balance)
  main = int(input("What do you want to do? \n (1)Withdraw    (2)Deposit   (Any)Exit System \n"))
  if main == 1:
    withdraw(balance)
  elif main == 2:
    deposit(balance)
  else:
    print("Closing...")
    break