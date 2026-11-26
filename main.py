user_balance = 5000
pincode = 1234
print("enter your atm card")
pin = int(input("Enter 4 digit pin: "))
if pin == pincode:
    print(f"current balance = Rs {user_balance}")
    choice= input("do you want to withdraw or deposit (W/D)?: ")
    if choice.lower() == "w":
        withdraw = int(input("enter the amount you want to withdraw in multiple of 500: "))
        if withdraw % 500 == 0 and withdraw > 0 :
            if withdraw > user_balance:
                print("insufficient balance.")
            else:
                print("Please collect your cash.")
                remaining_balance = user_balance - withdraw
                print(f"your updated balance is Rs {remaining_balance}")
        else:
            print("Invalid amount. Please enter a multiple of 500.")
    elif choice.upper() == "d":
        deposit = int(input("enter the amount you want to deposit in multiple of 500: "))
        if deposit % 500 == 0 and deposit > 0:
            remaining_balance = user_balance + deposit
            print(f"Your updated balance: Rs {remaining_balance} ")
        else:
            print("Invalid amount. Please enter a multiple of 500.")
    else:
        print("Enter only (W/D) ")
else:
    print("Invalid pin, Please enter correct code")
