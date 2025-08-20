# Функції
from ipaddress import summarize_address_range


# print('Hello')
# print('Прошрама працює')

#defenition визначення функції
# def <назва функції>(параметри):
# def my_func():
#     print('Hello')
#     print('Прошрама працює')
#
# # виклик функції
# # <назва функції>(параметри)
# my_func()

# параметри функції
# <назва функції>(параметри):
# функція яка показує суму чисел
# def show_sum(num1, num2):
#     summa = num1 + num2
# show_sum(1, 7)

# створити функцію яка приймає два числа як параметри та відображає всі числа між ними
# def show_range(start, end):
#     for num in range(start, end+1): # кінець включно
#         print(num, end=' ') # end=' ' замість нового рядка - пробіл
#
#     print() # в кінці перехід на новий рядок
# show_range(1, 10)
# show_range(100, 105)
# end = 20
# show_range(1, end)
# show_range(1, end-5)

# напишіть функцію яка малює вертикальні та горизонтальні лінії

# def draw_line(length, symbol, is_horiz): # True or False
#     if is_horiz:
#         print(symbol*length)
#     else:
#         for i in range(length):
#             print(symbol)
#
# draw_line(5, '-', True)
# draw_line(5, '*', False)


# функція яка рахує суму чисел

def get_sum(a, b):
    res = a + b

    # повертаємо результат
    return res
    # за необхідністю прінтуємо
    print(res)

get_sum(2, 7)

# або призначаємо змінну:
#
summa = get_sum(2, 7)
print(summa)