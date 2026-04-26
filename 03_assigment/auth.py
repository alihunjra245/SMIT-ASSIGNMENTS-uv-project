import data

def verify_pin():
    attempts = 3

    while attempts > 0:
        entered_pin = input("Enter PIN: ")

        if entered_pin == data.pin:
            return True
        else:
            attempts -= 1
            print("Wrong PIN")

    return False