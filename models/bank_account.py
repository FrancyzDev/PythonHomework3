from uuid import uuid4
from models.currency import CURRENCY, exchange_rates

class BankAccount:
    @property
    def account_id(self):
        return self.__account_id

    @account_id.setter
    def account_id(self, value):
        self.__account_id = value

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        self.__owner = value

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Недопустиме значення балансу")
        self.__balance = round(value, 2)

    @property
    def currency(self):
        return self.__currency

    @currency.setter
    def currency(self, value):
        if not isinstance(value, CURRENCY):
            raise ValueError("Недопустиме значення для валюти")
        self.__currency = value

    @staticmethod
    def generate_account_id():
        return str(uuid4()).replace('-', '')[0:12]

    def change_currency(self, new_currency: CURRENCY):
        if self.currency == new_currency:
            print(f"Валюта вже {new_currency.value}")
            return

        try:
            balance_in_usd = self.balance * exchange_rates[self.currency]

            new_balance = balance_in_usd / exchange_rates[new_currency]

            self.balance = new_balance
            self.currency = new_currency

            print(f"Баланс конвертовано: {new_balance:.2f} {new_currency.value}")

        except KeyError as err:
            print(f"Помилка: невідомий курс для {err}")
        except Exception as err:
            print(f"Помилка при конвертації: {err}")

    def __init__(self, account_id: str, owner: str, balance: float, currency: CURRENCY):
        self.account_id = account_id
        self.owner = owner
        self.balance = balance
        self.currency = currency

    def __str__(self):
        return f"Details of {self.account_id}\nOwner: {self.owner}\nBalance: {self.balance} {self.currency.value}"

    def __repr__(self):
        return f"BankAccount(account_id={self.account_id}, owner='{self.owner}', balance={self.balance}, currency={self.currency})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return  self.owner == other.owner and self.balance == other.balance and self.currency == other.currency

    def __bool__(self):
        return self.balance != 0

    def __add__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        self.balance += other
        return self

    def __sub__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        self.balance -= other
        return self