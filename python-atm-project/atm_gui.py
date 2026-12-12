"""
ATM / Bank Simulation - window (GUI) version using Tkinter.
Same rules as the console version: hashed PINs, 3-attempt lock, data saved in accounts.json.
"""

import hashlib
import json
import os
import secrets
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, simpledialog

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "accounts.json")
MAX_ATTEMPTS = 3
WITHDRAW_LIMIT = 25000
HASH_ROUNDS = 100_000

# Colours
BG = "#06100c"
PANEL = "#0d1a15"
GREEN = "#0f9d6b"
GREEN_HOVER = "#13c186"
TEAL = "#67e8f9"
TEXT = "#e8f3ee"
MUTED = "#93aaa0"
BAD = "#ff7a90"
GOOD = "#86efac"


# ---------------------------------------------------------------
# PIN security and file handling
# ---------------------------------------------------------------
def hash_pin(pin, salt):
    return hashlib.pbkdf2_hmac("sha256", pin.encode(), bytes.fromhex(salt), HASH_ROUNDS).hex()


def set_pin(account, pin):
    account["salt"] = secrets.token_hex(16)
    account["pin_hash"] = hash_pin(pin, account["salt"])


def check_pin(account, pin):
    return secrets.compare_digest(hash_pin(pin, account["salt"]), account["pin_hash"])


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
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        os.replace(DATA_FILE, DATA_FILE + ".broken")
        accounts = default_accounts()
        save_accounts(accounts)
        return accounts


def add_history(account, kind, amount):
    account["history"].append({
        "type": kind,
        "amount": amount,
        "balance": account["balance"],
        "time": datetime.now().strftime("%d-%m-%Y %H:%M"),
    })


# ---------------------------------------------------------------
# The application window
# ---------------------------------------------------------------
class ATMApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python ATM")
        self.geometry("460x640")
        self.configure(bg=BG)
        self.resizable(False, False)

        self.accounts = load_accounts()
        self.number = None          # logged in account number
        self.show_login()

    # ----- small widget helpers -----
    def clear(self):
        for widget in self.winfo_children():
            widget.destroy()

    def label(self, parent, text, size=11, color=TEXT, bold=False, **kw):
        font = ("Segoe UI", size, "bold" if bold else "normal")
        return tk.Label(parent, text=text, font=font, fg=color, bg=parent["bg"], **kw)

    def button(self, parent, text, command, width=18):
        btn = tk.Button(parent, text=text, command=command, width=width,
                        font=("Segoe UI", 11, "bold"), fg="white", bg=GREEN,
                        activebackground=GREEN_HOVER, activeforeground="white",
                        relief="flat", cursor="hand2", pady=8)
        btn.bind("<Enter>", lambda e: btn.config(bg=GREEN_HOVER))
        btn.bind("<Leave>", lambda e: btn.config(bg=GREEN))
        return btn

    def entry(self, parent, show=None):
        return tk.Entry(parent, show=show, font=("Segoe UI", 13), width=22,
                        bg=BG, fg="white", insertbackground="white",
                        relief="flat", highlightthickness=1,
                        highlightbackground="#2a3d35", highlightcolor=GREEN)

    # ----- login screen -----
    def show_login(self):
        self.clear()
        self.number = None

        card = tk.Frame(self, bg=PANEL, padx=30, pady=26)
        card.pack(pady=(50, 20))

        self.label(card, "ATM", 30, "white", True).pack()
        self.label(card, "Sign in with your account number and PIN", 10, MUTED).pack(pady=(0, 18))

        self.label(card, "Account number", 10, "#6ee7b7").pack(anchor="w")
        self.acc_entry = self.entry(card)
        self.acc_entry.pack(pady=(4, 12), ipady=6)

        self.label(card, "PIN", 10, "#6ee7b7").pack(anchor="w")
        self.pin_entry = self.entry(card, show="*")
        self.pin_entry.pack(pady=(4, 12), ipady=6)

        self.button(card, "Sign in", self.do_login, 22).pack(pady=(8, 6))
        self.login_msg = self.label(card, "", 10, BAD, wraplength=280)
        self.login_msg.pack()

        demo = tk.Frame(self, bg=PANEL, padx=20, pady=12)
        demo.pack()
        self.label(demo, "Demo Login", 10, TEAL, True).pack()
        self.label(demo, "Account: 1001     PIN: 1111", 10, TEXT).pack(pady=(4, 0))
        self.label(demo, "Accounts 1001 to 1003 are available", 9, MUTED).pack()

        self.acc_entry.focus()
        self.bind("<Return>", lambda e: self.do_login())

    def do_login(self):
        number = self.acc_entry.get().strip()
        pin = self.pin_entry.get().strip()
        account = self.accounts.get(number)

        if account is None or pin == "":
            self.login_msg.config(text="Invalid account number or PIN.")
            return
        if account["locked"]:
            self.login_msg.config(text="This account is locked. Please contact the bank.")
            return

        if check_pin(account, pin):
            account["failed"] = 0
            save_accounts(self.accounts)
            self.number = number
            self.unbind("<Return>")
            self.show_menu()
            return

        account["failed"] += 1
        left = MAX_ATTEMPTS - account["failed"]
        if left <= 0:
            account["locked"] = True
            self.login_msg.config(text="Too many wrong attempts. Account locked.")
        else:
            self.login_msg.config(text=f"Wrong PIN. {left} attempt(s) left.")
        save_accounts(self.accounts)
        self.pin_entry.delete(0, tk.END)

    # ----- main menu -----
    @property
    def account(self):
        return self.accounts[self.number]

    def show_menu(self):
        self.clear()

        top = tk.Frame(self, bg=PANEL, padx=20, pady=18)
        top.pack(fill="x", padx=20, pady=(24, 12))
        self.label(top, f"Welcome, {self.account['name']}", 15, "white", True).pack(anchor="w")
        self.label(top, f"Account {self.number}", 10, MUTED).pack(anchor="w")
        self.label(top, "Available balance", 10, "#6ee7b7").pack(anchor="w", pady=(12, 0))
        self.balance_label = self.label(top, "", 24, "white", True)
        self.balance_label.pack(anchor="w")

        grid = tk.Frame(self, bg=BG)
        grid.pack(pady=8)
        items = [
            ("Deposit", self.deposit), ("Withdraw", self.withdraw),
            ("Transfer", self.transfer), ("Mini statement", self.statement),
            ("Change PIN", self.change_pin), ("Logout", self.show_login),
        ]
        for i, (text, command) in enumerate(items):
            self.button(grid, text, command, 17).grid(row=i // 2, column=i % 2, padx=8, pady=8)

        self.msg = self.label(self, "", 11, GOOD, wraplength=400)
        self.msg.pack(pady=14)
        self.refresh()

    def refresh(self):
        self.balance_label.config(text=f"Rs. {self.account['balance']:,}")

    def say(self, text, good=True):
        self.msg.config(text=text, fg=GOOD if good else BAD)

    def save(self):
        save_accounts(self.accounts)
        self.refresh()

    # ----- operations -----
    def ask_amount(self, title, prompt):
        amount = simpledialog.askinteger(title, prompt, parent=self, minvalue=1)
        return amount  # None if cancelled

    def deposit(self):
        amount = self.ask_amount("Deposit", "Enter amount to deposit (Rs.):")
        if amount is None:
            return
        self.account["balance"] += amount
        add_history(self.account, "Deposit", amount)
        self.save()
        self.say(f"Rs. {amount:,} deposited successfully.")

    def withdraw(self):
        amount = self.ask_amount("Withdraw", "Enter amount to withdraw (Rs.):")
        if amount is None:
            return
        if amount > WITHDRAW_LIMIT:
            self.say(f"Limit per withdrawal is Rs. {WITHDRAW_LIMIT:,}.", False)
        elif amount % 500 != 0:
            self.say("Amount must be a multiple of 500.", False)
        elif amount > self.account["balance"]:
            self.say("Insufficient balance.", False)
        else:
            self.account["balance"] -= amount
            add_history(self.account, "Withdraw", amount)
            self.save()
            self.say(f"Please collect your cash: Rs. {amount:,}")

    def transfer(self):
        receiver_no = simpledialog.askstring("Transfer", "Receiver account number:", parent=self)
        if receiver_no is None:
            return
        receiver_no = receiver_no.strip()
        if receiver_no == self.number:
            self.say("You cannot transfer money to your own account.", False)
            return
        if receiver_no not in self.accounts:
            self.say("Receiver account not found.", False)
            return

        receiver = self.accounts[receiver_no]
        amount = self.ask_amount("Transfer", f"Amount to send to {receiver['name']} (Rs.):")
        if amount is None:
            return
        if amount > self.account["balance"]:
            self.say("Insufficient balance.", False)
            return

        self.account["balance"] -= amount
        receiver["balance"] += amount
        add_history(self.account, f"Sent to {receiver_no}", amount)
        add_history(receiver, f"Received from {self.number}", amount)
        self.save()
        self.say(f"Rs. {amount:,} sent to {receiver['name']}.")

    def statement(self):
        win = tk.Toplevel(self, bg=PANEL)
        win.title("Mini statement")
        win.geometry("640x260")
        text = tk.Text(win, bg=BG, fg=TEXT, font=("Consolas", 10), relief="flat", padx=10, pady=10)
        text.pack(fill="both", expand=True, padx=10, pady=10)

        history = self.account["history"][-5:]
        if not history:
            text.insert("end", "No transactions yet.")
        for t in history:
            text.insert("end", f"{t['time']} | {t['type']:<22} | Rs. {t['amount']:>8,} | "
                               f"Balance: Rs. {t['balance']:,}\n")
        text.config(state="disabled")

    def change_pin(self):
        old = simpledialog.askstring("Change PIN", "Current PIN:", parent=self, show="*")
        if old is None:
            return
        if not check_pin(self.account, old.strip()):
            self.say("Wrong PIN.", False)
            return
        new = simpledialog.askstring("Change PIN", "New 4-digit PIN:", parent=self, show="*")
        if new is None:
            return
        new = new.strip()
        if len(new) != 4 or not new.isdigit():
            self.say("PIN must be exactly 4 digits.", False)
            return
        confirm = simpledialog.askstring("Change PIN", "Confirm new PIN:", parent=self, show="*")
        if confirm is None or confirm.strip() != new:
            self.say("PINs do not match. PIN not changed.", False)
            return
        set_pin(self.account, new)
        self.save()
        self.say("PIN changed successfully.")


if __name__ == "__main__":
    ATMApp().mainloop()
