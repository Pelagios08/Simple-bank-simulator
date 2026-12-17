
import hashlib
import json
import os
from datetime import datetime

MAX_AMOUNT = 10000000


def load_data(path):
    """Read accounts from JSON. Return (data, warning)."""
    if not os.path.exists(path):
        return {"users": {}}, ""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict) or not isinstance(data.get("users"), dict):
            raise ValueError("wrong structure")
        return data, ""
    except (OSError, ValueError):
        # Keep a copy of the damaged file, then start with empty data
        os.replace(path, path + ".broken")
        return {"users": {}}, "Data file was damaged. A backup was saved."


def save_data(path, data):
    """Write all accounts to the JSON file."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def hash_pin(pin):
    """Store a hash instead of the real PIN."""
    return hashlib.sha256(pin.encode("utf-8")).hexdigest()


def check_pin_format(pin):
    if len(pin) != 4 or not pin.isdecimal():
        raise ValueError("PIN must be exactly 4 digits.")


def parse_amount(text):
    text = text.strip()
    if not text.isdecimal():
        raise ValueError("Enter a whole positive number.")
    amount = int(text)
    if amount < 1 or amount > MAX_AMOUNT:
        raise ValueError("Amount must be from 1 to %d." % MAX_AMOUNT)
    return amount


def add_history(user, text):
    time = datetime.now().strftime("%d.%m %H:%M")
    user["history"].append(time + "  " + text)


def register(data, login, pin):
    login = login.strip().lower()
    if len(login) < 3 or not login.isalnum():
        raise ValueError("Login: at least 3 letters or digits.")
    if login in data["users"]:
        raise ValueError("This login is already taken.")
    check_pin_format(pin)
    data["users"][login] = {"pin": hash_pin(pin), "balance": 0, "history": []}
    return login


def sign_in(data, login, pin):
    login = login.strip().lower()
    user = data["users"].get(login)
    if user is None or user["pin"] != hash_pin(pin):
        raise ValueError("Wrong login or PIN.")
    return login


def deposit(data, login, text):
    amount = parse_amount(text)
    user = data["users"][login]
    user["balance"] += amount
    add_history(user, "Deposit +%d" % amount)


def withdraw(data, login, text):
    amount = parse_amount(text)
    user = data["users"][login]
    if amount > user["balance"]:
        raise ValueError("Not enough money.")
    user["balance"] -= amount
    add_history(user, "Withdraw -%d" % amount)


def transfer(data, sender, receiver, text):
    receiver = receiver.strip().lower()
    if receiver not in data["users"]:
        raise ValueError("Receiver not found.")
    if receiver == sender:
        raise ValueError("You cannot send money to yourself.")
    amount = parse_amount(text)
    source = data["users"][sender]
    target = data["users"][receiver]
    if amount > source["balance"]:
        raise ValueError("Not enough money.")
    source["balance"] -= amount
    target["balance"] += amount
    add_history(source, "To %s -%d" % (receiver, amount))
    add_history(target, "From %s +%d" % (sender, amount))


def change_pin(data, login, old_pin, new_pin):
    sign_in(data, login, old_pin)
    check_pin_format(new_pin)
    data["users"][login]["pin"] = hash_pin(new_pin)


def delete_account(data, login, pin):
    sign_in(data, login, pin)
    if data["users"][login]["balance"] > 0:
        raise ValueError("Withdraw all money first.")
    del data["users"][login]
