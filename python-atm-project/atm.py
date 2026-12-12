"""
ATM / Bank Simulation
Console project using functions, dictionaries, lists, loops and file handling (JSON).

Security features:
  - PINs are never stored as plain text (salted PBKDF2 hash).
  - PIN input is hidden while typing.
  - 3 wrong PINs lock the account permanently (saved in the file).
  - Data is saved safely, so the file cannot be half-written.
"""

import getpass
import hashlib
import json
import os
import secrets
from datetime import datetime

DATA_FILE = "accounts.json"
MAX_ATTEMPTS = 3
WITHDRAW_LIMIT = 25000
HASH_ROUNDS = 100_000


# ---------------------------------------------------------------
# PIN security
# ---------------------------------------------------------------
def hash_pin(pin, salt):
    """Return the hex hash of a PIN using the given salt."""
    return hashlib.pbkdf2_hmac("sha256", pin.encode(), bytes.fromhex(salt), HASH_ROUNDS).hex()


def set_pin(account, pin):
    """Store a new PIN as salt + hash (never the PIN itself)."""
    account["salt"] = secrets.token_hex(16)
    account["pin_hash"] = hash_pin(pin, account["salt"])


def check_pin(account, pin):
    entered = hash_pin(pin, account["salt"])
    return secrets.compare_digest(entered, account["pin_hash"])


def read_pin(message):
    """Read a PIN without showing it on screen."""
    try:
        return getpass.getpass(message).strip()
    except (EOFError, KeyboardInterrupt):
        raise
    except Exception:
        return input(message).strip()  # some consoles do not support hidden input


def valid_pin(pin):
    return len(pin) == 4 and pin.isdigit()


# ---------------------------------------------------------------
# File handling
# ---------------------------------------------------------------
def new_account(name, pin, balance):
    account = {"name": name, "balance": balance, "history": [], "failed": 0, "locked": False}
    set_pin(account, pin)
    return account


def default_accounts():
    return {
        "1001": new_account("Ali Raza", "1111", 25000),
        "1002": new_account("Ayesha Khan", "2222", 48000),
        "1003": new_account("Hamza Ahmed", "3333", 10000),
    }


def save_accounts(accounts):
    """Write to a temporary file first, then replace the real file."""
    temp = DATA_FILE + ".tmp"
    with open(temp, "w") as f:
        json.dump(accounts, f, indent=4)
    os.replace(temp, DATA_FILE)


def load_accounts():
    if not os.path.exists(DATA_FILE):
        accounts = default_accounts()
        save_accounts(accounts)
        return accounts

    try:
        with open(DATA_FILE, "r") as f:
            accounts = json.load(f)
    except (json.JSONDecodeError, OSError):
        backup = DATA_FILE + ".broken"
        os.replace(DATA_FILE, backup)
        print(f"Data file was damaged. A copy was kept as {backup}. Starting fresh.")
        accounts = default_accounts()
        save_accounts(accounts)
    return accounts


# ---------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------
def add_history(account, kind, amount):
    account["history"].append({
        "type": kind,
        "amount": amount,
        "balance": account["balance"],
        "time": datetime.now().strftime("%d-%m-%Y %H:%M"),
    })


def ask_amount(message):
    """Keep asking until the user enters a valid positive whole number."""
    while True:
        value = input(message).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("Invalid amount. Enter a positive whole number.")


# ---------------------------------------------------------------
# ATM operations
# ---------------------------------------------------------------
def check_balance(account):
    print(f"\nCurrent balance: Rs. {account['balance']:,}")


def deposit(account):
    amount = ask_amount("Enter amount to deposit: Rs. ")
    account["balance"] += amount
    add_history(account, "Deposit", amount)
    print(f"Rs. {amount:,} deposited successfully.")


def withdraw(account):
    amount = ask_amount("Enter amount to withdraw: Rs. ")
    if amount > WITHDRAW_LIMIT:
        print(f"Limit per withdrawal is Rs. {WITHDRAW_LIMIT:,}.")
    elif amount % 500 != 0:
        print("Amount must be a multiple of 500.")
    elif amount > account["balance"]:
        print("Insufficient balance.")
    else:
        account["balance"] -= amount
        add_history(account, "Withdraw", amount)
        print(f"Please collect your cash: Rs. {amount:,}")


def transfer(accounts, sender_no):
    receiver_no = input("Enter receiver account number: ").strip()
    if receiver_no == sender_no:
        print("You cannot transfer money to your own account.")
        return
    if receiver_no not in accounts:
        print("Receiver account not found.")
        return

    sender = accounts[sender_no]
    receiver = accounts[receiver_no]
    amount = ask_amount(f"Enter amount to send to {receiver['name']}: Rs. ")

    if amount > sender["balance"]:
        print("Insufficient balance.")
        return

    sender["balance"] -= amount
    receiver["balance"] += amount
    add_history(sender, f"Sent to {receiver_no}", amount)
    add_history(receiver, f"Received from {sender_no}", amount)
    print(f"Rs. {amount:,} sent to {receiver['name']}.")


def mini_statement(account):
    print("\n----- Last 5 transactions -----")
    if not account["history"]:
        print("No transactions yet.")
        return
    for t in account["history"][-5:]:
        print(f"{t['time']} | {t['type']:<22} | Rs. {t['amount']:>8,} | Balance: Rs. {t['balance']:,}")


def change_pin(account):
    if not check_pin(account, read_pin("Enter current PIN: ")):
        print("Wrong PIN.")
        return
    new = read_pin("Enter new 4-digit PIN: ")
    if not valid_pin(new):
        print("PIN must be exactly 4 digits.")
        return
    if read_pin("Confirm new PIN: ") != new:
        print("PINs do not match. PIN not changed.")
        return
    set_pin(account, new)
    print("PIN changed successfully.")


# ---------------------------------------------------------------
# Login and menu
# ---------------------------------------------------------------
def login(accounts):
    """Return the account number if login succeeds, otherwise None."""
    number = input("\nEnter account number: ").strip()
    account = accounts.get(number)

    # same message for unknown and wrong accounts, so nobody can guess valid numbers
    if account is None:
        read_pin("Enter PIN: ")
        print("Invalid account number or PIN.")
        return None

    if account["locked"]:
        print("This account is locked. Please contact the bank.")
        return None

    while account["failed"] < MAX_ATTEMPTS:
        if check_pin(account, read_pin("Enter PIN: ")):
            account["failed"] = 0
            save_accounts(accounts)
            print(f"\nWelcome, {account['name']}!")
            return number
        account["failed"] += 1
        left = MAX_ATTEMPTS - account["failed"]
        save_accounts(accounts)
        if left > 0:
            print(f"Wrong PIN. {left} attempt(s) left.")

    account["locked"] = True
    save_accounts(accounts)
    print("Too many wrong attempts. This account is now locked.")
    return None


def atm_menu(accounts, number):
    account = accounts[number]
    while True:
        print("\n========== ATM MENU ==========")
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer money")
        print("5. Mini statement")
        print("6. Change PIN")
        print("7. Logout")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            check_balance(account)
        elif choice == "2":
            deposit(account)
        elif choice == "3":
            withdraw(account)
        elif choice == "4":
            transfer(accounts, number)
        elif choice == "5":
            mini_statement(account)
        elif choice == "6":
            change_pin(account)
        elif choice == "7":
            save_accounts(accounts)
            print("Thank you for using our ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 7.")
            continue

        save_accounts(accounts)  # save after every operation


def main():
    accounts = load_accounts()
    print("=== Welcome to the Python ATM ===")
    try:
        while True:
            number = login(accounts)
            if number:
                atm_menu(accounts, number)
            if input("\nStart another session? (y/n): ").strip().lower() != "y":
                break
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended.")
    finally:
        save_accounts(accounts)
        print("Program closed.")


if __name__ == "__main__":
    main()
