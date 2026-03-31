import json
import os 

option = int(input("Enter '1' to Login or '2' to create a New Account: "))
while (option !=1) and (option !=2):
    option = int(input("Enter '1' to Login or '2' to create a New Account: "))

def create_account():
    name = input("Enter ur Name : ")
    income = float(input("How much is ur income ? :"))
    user = {
        "name" : name,
        "income": income,
        "expenses" : []
        }
    with open("user_data.json", "w") as f:
        json.dump(user,f)
    print("Account created successfully! Welcome " + name + "!")

def login():
    with open("user_data.json", "r") as f:
        user = json.load(f)
        print("Welcome Back "+ str(user["name"])+"!!! Ur income is "+str(user["income"])+"$")


if option == 1:
    login()
else:
    create_account()
    