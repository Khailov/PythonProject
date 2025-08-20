from itertools import count
from unittest.mock import AsyncMock  # Завдання 1
        # Створіть список чисел [1, 8, -5, 9]
        #  Виведіть на екран елементи цього списку
        #  Збільшіть кожне число в 3 рази та виведіть результат
        #  Замініть усі числа більші 10 на 0 та виведіть результат

# nums = [1, 8, -5, 9]
#
# print(nums)
#
# for i in range(len(nums)):
#     nums[i] *= 3
# print(nums)
#
# for i in range(len(nums)):
#     if nums[i] > 10:
#         nums[i] = 0
# print(nums)

        # Завдання 2
        # Користувач вводить числа, поки не введе -1. Збережіть усі
        # ці числа в список. Виведіть їхню кількість, суму, мінімальне,
        # максимальне та середнє.

# nums = []
# while True:
#     num = int(input('введіть число  '))
#     if num == -1:
#         break
#     else:
#         nums.append(num)
# print(nums)
# print(len(nums))
# print(sum(nums))
# print(min(nums))
# print(max(nums))
# print(sum(nums)/len(nums))

        # Завдання 3
        # Користувач вводить числа, поки не введе 0. Створіть два
        # нових списки: з додатніми та від’ємними числами.
        # Виведіть елементи обох списків на екран.

# nums_posytiv = []
# nums_negativ = []
# while True:
#     num = int(input('Введіть число  '))
#     if num == 0:
#         break
#     elif num > 0:
#         nums_posytiv.append(num)
#     else:
#         nums_negativ.append(num)
# print(nums_posytiv)
# print(nums_negativ)

        # Завдання 4
        # Допоможіть користувачу створити набір з унікальних
        # чисел.
        # Спочатку користувач вводить кількість чисел, після чого
        # самі числа. Якщо число нове, то добавте його в список. Якщо
        # число уже є в списку, виведіть повідомлення про це.
        # Продовжуйте, поки не назбираєте потрібну кількість
        # чисел


amount = int(input('Введіть необхідну кількіть чисел '))
count = 0
unique_nums = []

while True:

    num = int(input('Введіть число: '))

    # print(unique_nums)

    if len(unique_nums) == amount:
        print('Кінець циклу')
        break

    elif num in unique_nums:
        print('Вкажіть унікальне число')
        continue
    else:
        unique_nums.append(num)

print(unique_nums)




