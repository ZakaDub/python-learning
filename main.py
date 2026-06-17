from account import Account, SavingsAccount, CreditAccount
from bank import Bank


bank = Bank([])

# Создание счетов
acc1 = SavingsAccount("Alex", 1000, 10)
acc2 = CreditAccount("John", 500, 300)
acc3 = Account("Kate", 200)

# Добавление в банк
bank.add_account(acc1)
bank.add_account(acc2)
bank.add_account(acc3)

# Просмотр счетов
bank.show_accounts()

# Пополнение
acc1.deposit(200)
acc2.deposit(100)
acc3.deposit(50)

# Проверка баланса
print(acc1.get_balance())
print(acc2.get_balance())
print(acc3.get_balance())

# Обычное снятие
acc3.withdraw(100)
print(acc3.get_balance())

# Попытка уйти ниже 0 у обычного счета
acc3.withdraw(1000)

# Кредитный счет
acc2.withdraw(700)
print(acc2.get_balance())

# Попытка превысить кредитный лимит
acc2.withdraw(200)

# Начисление процентов
acc1.add_interest()
print(acc1.get_balance())

# Поиск счета
found = bank.find_account("Alex")
print(found)

# Несуществующий счет
print(bank.find_account("NotExists"))

# Пополнение неправильной суммой
acc1.deposit(-100)

# Снятие неправильной суммы
acc1.withdraw(-50)

# Финальное состояние
bank.show_accounts()