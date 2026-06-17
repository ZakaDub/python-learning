from account import Account, SavingsAccount, CreditAccount


class Bank:
    def __init__(self, arr):
        self.accounts_list = arr
    
    def add_account(self, account):
        self.accounts_list.append(account)
        
    def show_accounts(self):
        for i in self.accounts_list:
            print(f"{i.owner} - {i.get_balance()}")
    
    def find_account(self, owner):
        for i in self.accounts_list:
            if i.owner == owner:
                return i
        
        return None