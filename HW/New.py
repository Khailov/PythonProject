# from queue import PriorityQueue  # Завдання 3
#             # Створіть клас Circle з атрибутом radius. Додайте метод для
#             # отримання площі кола
#
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     def get_area(self):
#         aria = self.radius ** 2 * 3.14
#         return aria
#
# Circle(radius=4)
#
# circle1 = Circle(radius=4)
# circle2 = Circle(radius=10)
#
#
# aria1 = circle1.get_area()
# aria2 = circle2.get_area()
#
# print(aria1)
# print(aria2)
#

            # Завдання 4
            # Створіть клас BankAccount з атрибутами owner та balance.
            # Додайте метод deposit для поповнення рахунку
            # Додайте метод withdraw для зняття грошей з рахунку
            # Додайте метод info для виведення інформації про баланс


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, summ):
        self.balance += summ

    def withdraw(self, summ):
        self.balance -= summ

    def info(self):
        print(f'Рахунок {self.balance}, для {self.owner}')

user1 = input("Введіть імя клієнта: ")
balans1 = int(input("Введіть баланс: "))
acaunt1 = BankAccount(owner=user1,balance=balans1)

acaunt1.deposit(1000)
acaunt1.info()





