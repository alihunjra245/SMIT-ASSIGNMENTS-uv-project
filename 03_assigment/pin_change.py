import data

def change_pin():
    new_pin = input("New PIN: ")

    if len(new_pin) == 4 and new_pin.isdigit():
        data.pin = new_pin
        print("PIN changed")