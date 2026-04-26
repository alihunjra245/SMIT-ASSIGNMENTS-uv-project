import data

def fast_cash():
    options = [100, 500, 1000, 5000]

    print("\n--- Fast Cash ---")

    for i, amount in enumerate(options, 1):
        print(f"{i}. {amount}")

    choice = input("Select option: ")

    if choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(options):
            amount = options[choice - 1]

            if amount <= data.balance:
                data.balance -= amount
                data.transactions.append(f"Fast Cash: {amount}")

                print(f"Collect your cash: {amount}")
                print(f"Remaining Balance: {data.balance}")
            else:
                print("Insufficient balance.")
        else:
            print("Invalid option.")
    else:
        print("Please enter numbers only.")