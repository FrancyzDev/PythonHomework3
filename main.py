from models.bank_account import BankAccount
from models.currency import CURRENCY

if __name__ == "__main__":
    A1 = BankAccount(account_id=BankAccount.generate_account_id(), owner="Maltsev Artem", balance=1000, currency=CURRENCY.UAH)
    A2 = BankAccount(account_id=BankAccount.generate_account_id(), owner="Maltsev Artem", balance=1000, currency=CURRENCY.UAH)
    print(A1 == A2)
    A1.change_currency(CURRENCY.USD)
    A1.change_currency(CURRENCY.UAH)
    print(A1)
    A1 -= 1000
    print(A1.__bool__())
    A1 += 1
    print(A1.__bool__())
    print(repr(A1))
    