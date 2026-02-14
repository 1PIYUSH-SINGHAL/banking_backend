class Account:
    def __init__(self, id: int, name: str, balance: int):
        self.id = id
        self.name = name
        self.balance = balance

    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance
        }
    
    @staticmethod
    def fromDict(data:dict):
        return Account(data["id"], data["name"], data["balance"])