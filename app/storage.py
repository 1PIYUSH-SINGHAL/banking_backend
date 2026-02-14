import os
import json
from app.models import Account

DATA_FILE = "data.json"

def loadAccount():
    if not os.path.exists(DATA_FILE):
        return []
    
    with open(DATA_FILE, "r") as file:
        data = json.load(file)
        return [Account.fromDict(acc) for acc in data]

def saveAccount(accounts):
    with open(DATA_FILE, "w") as file:
        json.dump([Account.toDict(acc) for acc in accounts],file,indent=4)