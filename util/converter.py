from abc import ABC, abstractmethod
from users.user import *
from products.product import Product
# Write your code here


class Converter(ABC):
    @abstractmethod
    def convert(self, dataFrame, *args) -> list:
        pass

    def print(self, objects):
        for item in objects:
            print(item.describe())


class CashierConverter(Converter):
    def convert(self, dataFrame, *args) -> list:
        # Write your code here
        cashiers = []
        for index, row in dataFrame.iterrows():
            cashier = Cashier(
                row['dni'],
                row['name'],
                row['age'],
                row['timetable'],
                row['salary']
            )
            cashiers.append(cashier)
        return cashiers

class CustomerConverter(Converter):
    # Write your code here
    def convert(self, dataFrame, *args) -> list:
        # Write your code here
        customers = []
        for index, row in dataFrame.iterrows():
            customer = Customer(
                row['dni'],
                row['name'],
                row['age'],
                row['email'],
                row['postalcode']
            )
            customers.append(customer)
        return customers


class ProductConverter(Converter):
    # Write your code here
    def convert(self, dataFrame, *args) -> list:
        # Write your code here
        products = []
        product_class = args[0]
        for index, row in dataFrame.iterrows():
            product = product_class(
                row['id'],
                row['name'],
                row['price']
            )
            products.append(product)
        return products
