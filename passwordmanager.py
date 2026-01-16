from cryptography.fernet import Fernet  # type: ignore[import-not-found]
import os


def ret_key():
    if not os.path.exists("key.key"):
        key = Fernet.generate_key()
        with open("key.key", "wb") as f:
            f.write(key)
        return key

    with open("key.key", "rb") as f:
        return f.read()


base_key = ret_key()
fer = Fernet(base_key)


def view():
    try:
        with open('passwords.txt', 'r') as f:
            for line in f.readlines():
                data = line.rstrip()
                user, psw = data.split("|")
                decrypted = fer.decrypt(psw.encode()).decode()
                print("User:", user, "| Password:", decrypted)

    except FileNotFoundError:
        print("No passwords stored yet. Add one first.")


def add():
    usn = input("\nEnter A Username: ")
    pwd = input("Enter a Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(usn + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    m = input("Enter the mode: \n1.View \n2.Add \n3.type q to quit")
    if m == 'q':
        break

    if m == "1":
        print("\nYou have chosen to view a Password")
        view()

    elif m == "2":
        print("\nYou have chosen to Add a Password")
        add()

    else:
        print("You have chosen the invalid option!")
