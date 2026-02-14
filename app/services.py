from app.models import Account
from app.storage import loadAccount, saveAccount

def createAccount(name: str, initialBalance: int):
    accounts = loadAccount()
    account_id = len(accounts) + 1
    new_account = Account(account_id, name, initialBalance)
    accounts.append(new_account)
    saveAccount(accounts)
    return new_account

def deposit(account_id: int, amount: float):
    accounts = loadAccount()
    for acc in accounts:
        if acc.id == account_id:
            acc.balance += amount
            saveAccount(accounts)
            return acc
    return None

def withdraw(account_id: int, amount: float):
    accounts = loadAccount()
    for acc in accounts:
        if acc.account_id == account_id:
            if acc.balance >= amount:
                acc.balance -= amount
                saveAccount(accounts)
                return acc
            else:
                raise ValueError("Insufficient funds")
    return None

def get_account(account_id: int):
    accounts = loadAccount()
    for acc in accounts:
        if acc.account_id == account_id:
            return acc
    return None