        # Завдання 1
        # Створіть клас Cart(кошик клієнта магазину) з атрибутами
        # client(ім’я клієнта) та items(список товарів).
        # Додайте метод який додає новий товар до кошика
        # Додайте метод який видаляє товар з кошика
        # Додайте метод для виведення інформації про кошик

# class Card:
#     def __init__(self, client):
#         self.client = client
#         self.items = []
#
#     def add_item(self, item):
#         self.items.append(item)
#         print(f'{item} додано до кошика клієтну {self.client}')
#
#     def remove_item(self, item):
#         if item in self.items:
#             self.items.remove(item)
#             print(f'{item} видалено з кошику клієнта {self.client}')
##         else:
#             print(f'{item} відсутній в кошику кліента {self.client}')
#
#     def show_info(self):
#         print(f'Кошик кліента {self.client}:')
#         if self.items:
#             for i, item in enumerate(self.items, 1):
#                 print(f'{i}. {item}')
#         else:
#             print("Кошик порожній")
#
#
# cart1 = Card('Євген')
# cart1.add_item('Яблуко')
# cart1.add_item('Груша')
# cart1.add_item('Слива')
# print()
# cart1.show_info()
# print()
# cart1.remove_item('Слива')
# print()
# cart1.show_info()


        # Завдання 2
        # Створіть клас Phone з атрибутами number та battery_level.
        # Додайте метод який зменшує заряд телефона(на скільки
        # зменшити відсотків передається як параметр), якщо він
        # опуститься нижче 20%, вивести повідомлення
        # Додайте метод для виведення інформації про телефон.

class Phone:
    def __init__(self, number, battery_level=100):
        self.number = number
        self.battery_level = battery_level

    def used_battery(self, percent):
        if percent < 0:
            print('Не вірне значення')
            return

        self.battery_level -= percent

        if self.battery_level < 0:
            self.battery_level = 0
            print("Телефон розряжено")

        elif self.battery_level < 20:
            print('Заряд батареї менше 20%')

    def show_info(self):
        print(f'Телефон абонента {self.number} має заряд {self.battery_level}%')

phone1 = Phone('+380501234567', 90)
phone1.used_battery(77)
phone1.show_info()
