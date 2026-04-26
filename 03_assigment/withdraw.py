import data

def withdraw_cash():
    amount = float(input("Enter amount: "))

    if amount <= data.balance:
        data.balance -= amount
        data.transactions.append(f"Withdraw {amount}")
        print("Cash collected")
    else:
        print("Insufficient balance")