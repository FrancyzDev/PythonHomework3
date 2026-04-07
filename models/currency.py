from enum import Enum

class CURRENCY(Enum):
    USD = "USD"
    EURO = "EUR"
    UAH = "UAH"

exchange_rates = {
    CURRENCY.USD: 1.0,
    CURRENCY.EURO: 1.15,
    CURRENCY.UAH: 0.023
}