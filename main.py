import os


account = {}
def create_account():
    Name = input("Enter your name: ")

    if Name in account:
        Name = input("Account already exixts")
    else:
        balance = int(input("Enter opening balance: "))   
        account[Name] = balance
        print("Your Account Created\nThank You ")




def deposite():
    Name = input("Enter your name: ")

    if Name in account:
        ammount = int(input("Enter ammount: "))
        account[Name] += ammount
        print("Your money deposite succesfully!")
    else:
        print("account is't found\n Thank you")    


def withdraw():
    Name = input("enter your name: ")
    if Name in account:
        ammount = int(input("Enter ammount "))

        if account[Name] >= ammount:
            account[Name] -= ammount
            print("withdraw succesfully!")
        else:
            print("plz check ammount\n Thank you")
    else:
        print("account is not exists")            


# def check_balance():
#     Name = input("Enter your name: ")
#     if Name in account:
#         print("Your Currten Balance:", account[Name])
#     else:
#         print("account is not found")    
def check_balance():
    name = input("Enter your name: ")

    if name in account:
        print("Current Balance:", account[name])
    else:
        print("Account not found.")
        
def main_menu():
    while True:
        print("---BANK MANAGEMENT---")
        print("1.create_account")
        print("2.deposite")
        print("3.withdraw")
        print("4.check_balance")
        print("5.exit")

        choice = input("ENTER YOUR choice! ")

        if choice == "1":
            create_account()
        elif choice == "2":
            deposite()    
        elif choice == "3":
         withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            print("Thank You For Using Bank")
            break
    
        else:
            print("This is Invalid choice for you")


main_menu()