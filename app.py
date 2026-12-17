
import os
import tkinter as tk
from tkinter import messagebox

import bank_logic as bank

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bank_data.json")

data, warning = bank.load_data(DATA_PATH)
user = ""

root = tk.Tk()
root.title("Python Bank")
root.geometry("420x520")
frame = tk.Frame(root)
frame.pack(pady=20)


def clear(title):
    """Remove old widgets and show a new page title."""
    for widget in frame.winfo_children():
        widget.destroy()
    tk.Label(frame, text=title, font=("Arial", 18, "bold")).pack(pady=10)


def field(caption, hidden=False):
    tk.Label(frame, text=caption).pack()
    entry = tk.Entry(frame, width=28, show="*" if hidden else "")
    entry.pack(pady=4)
    return entry


def button(text, command):
    tk.Button(frame, text=text, width=22, command=command).pack(pady=4)


def run(action, success, next_page):
    """Run a bank operation, save the data and show the result."""
    try:
        action()
        bank.save_data(DATA_PATH, data)
    except ValueError as error:
        messagebox.showerror("Error", str(error))
    except OSError:
        messagebox.showerror("Error", "Could not save the data file.")
    else:
        messagebox.showinfo("Done", success)
        next_page()


def start_page():
    global user
    user = ""
    clear("PYTHON BANK")
    login = field("Login")
    pin = field("PIN (4 digits)", hidden=True)

    def enter(operation, success):
        def action():
            global user
            user = operation(data, login.get(), pin.get())
        run(action, success, menu_page)

    button("Sign in", lambda: enter(bank.sign_in, "Welcome!"))
    button("Create account", lambda: enter(bank.register, "Account created."))
    button("Exit", root.destroy)


def menu_page():
    clear("User: " + user)
    balance = data["users"][user]["balance"]
    tk.Label(frame, text="Balance: %d KZT" % balance, font=("Arial", 14)).pack(pady=8)
    button("Deposit", lambda: amount_page("Deposit", bank.deposit))
    button("Withdraw", lambda: amount_page("Withdraw", bank.withdraw))
    button("Transfer", transfer_page)
    button("History", history_page)
    button("Change PIN", pin_page)
    button("Delete account", delete_page)
    button("Log out", start_page)


def amount_page(title, operation):
    """One page for both deposit and withdraw."""
    clear(title)
    amount = field("Amount")
    button("OK", lambda: run(lambda: operation(data, user, amount.get()),
                             title + " completed.", menu_page))
    button("Back", menu_page)


def transfer_page():
    clear("Transfer")
    receiver = field("Receiver login")
    amount = field("Amount")
    button("Send", lambda: run(
        lambda: bank.transfer(data, user, receiver.get(), amount.get()),
        "Money sent.", menu_page))
    button("Back", menu_page)


def history_page():
    clear("History")
    box = tk.Listbox(frame, width=45, height=15)
    box.pack(pady=4)
    for line in reversed(data["users"][user]["history"]):
        box.insert(tk.END, line)
    if box.size() == 0:
        box.insert(tk.END, "No operations yet.")
    button("Back", menu_page)


def pin_page():
    clear("Change PIN")
    old = field("Old PIN", hidden=True)
    new = field("New PIN", hidden=True)
    button("Save", lambda: run(
        lambda: bank.change_pin(data, user, old.get(), new.get()),
        "PIN changed.", menu_page))
    button("Back", menu_page)


def delete_page():
    clear("Delete account")
    pin = field("Enter PIN to confirm", hidden=True)

    def confirm():
        if messagebox.askyesno("Confirm", "Delete this account forever?"):
            run(lambda: bank.delete_account(data, user, pin.get()),
                "Account deleted.", start_page)

    button("Delete", confirm)
    button("Back", menu_page)


start_page()
if warning:
    messagebox.showwarning("Warning", warning)
root.mainloop()
