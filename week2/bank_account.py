# Class BankAccount with owner and balance (starts at 0)
# deposit(amount) adds money
# withdraw(amount) raises ValueError if balance is too low
# __str__ shows: Ali: Rs 5,000
# Bonus: keep a list of transactions

class BankAccount:
    def __init__(self,owner):
        self._owner=owner
        self._balance=0
    
    def deposite(self,amount):
        try:
            amt=int(amount)
        except ValueError:
            print("Invalid value")
              
        self._balance+=amount
        

    def __str__(self):
        return f"{self._owner} Rs {self._balance}"
        
    


ali=BankAccount("Ali")
ali.deposite("abc")

print(ali)