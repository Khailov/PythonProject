import random  # Завдання 1
from token import NUMBER

# Користувач вводить число від 1 до 9. Виведіть для нього
        # таблицю множення.
        # Наприклад для 5 це буде
        # 1х5=5
        # 2х5=10
        # …
        # 9х5=45
        # 10х5=50

#
# count = 0
# numb = int(input('Введіть число: '))
#
# for num in range(1, 11):
#
#     count += 1
#     num = numb * count
#     print(f'{numb}*{count} = {num}')

            # Завдання 2
            # Змініть завдання 1 так, щоб користувач вводив число поки
            # не введе правильне(від 1 до 9).

# count = 0
#
# while True:
#     numb = int(input('Введіть число: '))
#
#     if 0 < numb < 10:
#        break
#     print('Введіть число від 1 до 9')
#
# for num in range(1, 11):
#     count += 1
#     num = numb * count
#     print(f'{numb}*{count} = {num}')

            # Завдання 3
            # Користувач вводить початок та кінець діапазону. Також
            # він вводить число до тих пір поки воно не буде в середині
            # діапазону.
            # Виведіть всі числа діапазону, але введене число виведіть з
            # символом «!» по краях.
            # Наприклад, початок діапазону – 1, кінець діапазону – 10,
            # число посередині – 7. Тоді програма має показати
            # Практичне завдання
            # 1 2 3 4 5 6 !7! 8 9 10

# start = int(input('Введіть початок діапазону: '))
# end = int(input('Введіть кінець діапазону: '))
#
# while True:
#     choice = int(input('Вкажіть число: '))
#     if start <= choice <= end:
#         break
#     print('Число за межами діапазону')
#
# for num in range(start, end+1):
#
#     if num == choice:
#         print(f'!{num}!')
#     else:
#         print(num)

            # Завдання 4
            # Напишіть програму з таким функціоналом:
            # 1. Показати всі числа діапазону
            # 2. Показати всі числа діапазону у зворотньому порядку
            # 3. Сума всіх чисел з діапазону
            # 4. Вихід
            # Якщо користувач обирає 1-3, то він вводить межі
            # діапазону, після чого програма показує результат та знову
            # просить зробити вибір

# summ = 0
# while True:
#     print('1. Показати всі числа діапазону')
#     print('2. Показати всі числа діапазону у зворотньому порядку')
#     print('3. Сума всіх чисел з діапазону')
#     print('4. Вихід')
#     choice = int(input('Зробіть свій вибір: '))
#     if 1 <=choice <= 3:
#         start = int(input('Введіть початок діапазону: '))
#         end = int(input('Введіть кінець діапазону: '))
#         if choice == 1:
#             for i in range(start, end+1):
#                 print(i)
#         elif choice == 2:
#             for i in range(end, start-1, -1):
#                 print(i)
#         elif choice == 3:
#             for i in range(start, end+1):
#                 summ += i
#             print(summ)
#     elif choice == 4:
#         break
#     else:
#         print('не вірний вибір')
#         continue

        # Завдання 5
        # Напишіть гру «Вгадай число».
        # Користувач має відгадати число від 0 до 100. Коли
        # пропонує власне число, програма має вивести одне з
        # повідомлень:
        #  Замало
        #  Забагато
        #  Ви вгадали(кінець програми)
        # Після того як користувач відгадав число треба показати
        # скільки у нього пішло на це спроб.

# counter = 0
# numbers = list(range(1, 100))  # підглянуто в ChatGPT
# comp_choice = random.choice(numbers) # підглянуто в ChatGPT
#
# while True:
#     numb = int(input('Введіть число: '))
#     counter += 1
#     if numb < comp_choice:
#         print('Замало')
#     elif numb > comp_choice:
#         print('Забагато')
#     else:
#         print('Ви вгадали')
#         print(f'Здійснено {counter} спроб')
#         break



        # Завдання 6
        # Змініть завдання 5 так, щоб на можна було грати декілька
        # ігор.
        # Для цього програма пропонує вибір:
        # 1. Нова гра
        # 2. Вихід

counter = 0
numbers = list(range(1, 100))  # підглянуто в ChatGPT
comp_choice = random.choice(numbers) # підглянуто в ChatGPT
print(comp_choice)

while True:
    print('1. Нова гра')
    print('2. Вихід')
    user_coice = int(input('Зробіть вибір: '))

    if user_coice == 1:
        while True:
            numb = int(input('Введіть число: '))
            counter += 1
            if numb < comp_choice:
                print('Замало')

            elif numb > comp_choice:
                print('Забагато')

            elif numb == comp_choice:
                print()
                print('Ви вгадали')
                print(f'Здійснено {counter} спроб')
                print()
                break

    elif user_coice == 2:
        break






