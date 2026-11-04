def show_balance(balance):
    print(f"Your current balance is : ${balance:.2f}")
def deposit():
    amount=float(input("Enter the amount you would like to deposit"))
    if amount < 0 :
        print("Amount cannot be less than zero")
        return 0
    else :
        return amount
def withdraw(balance):
    amount=float(input("Enter the amount you would like to withdraw"))
    if amount > balance :
        print("Insufficient funds")
    elif amount<0:
        print("Amount cannot be less than zero")
    else :
        return amount
    
def main():
    balance=0
    running=False
    while running:
        print("----------Welcome to The Bank----------")
        print("1. Show balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice=input("Enter a choice (1/2/3/4/) :")
        if choice=="1":
            show_balance(balance)
        elif choice=="2":
            balance+=deposit()
        elif choice=="3":
            balance-=withdraw(balance)
        elif choice=="4":
            running=False
            print("Have a nice day")
        else :
            print("Invalid input!")
if "__name__"=="__main__":
    main()
