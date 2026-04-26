from auth import verify_pin
from balance import check_balance
from withdraw import withdraw_cash
from fast_cash import fast_cash
from pin_change import change_pin
from statement import mini_statement
import data

def atm_menu():
    print("Welcome", data.user_name)

    while True:
        print("\n1 Withdraw")
        print("2 Balance")
        print("3 Fast Cash")
        print("4 Statement")
        print("5 Change PIN")
        print("6 Exit")

        choice = input("Choose: ")

        if choice == "1":
            withdraw_cash()

        elif choice == "2":
            check_balance()

        elif choice == "3":
            fast_cash()

        elif choice == "4":
            mini_statement()

        elif choice == "5":
            change_pin()

        elif choice == "6":
            break

if verify_pin():
    atm_menu()