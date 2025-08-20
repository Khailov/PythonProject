        # Завдання 1
        # Напишіть функцію, яка повертає суму чисел з
        # списку. Список передається як параметр.


# def sum_list(numbers):
#     return sum(numbers)
#
# my_list = [1, 2, 3, 4, 5, 6, 7, 8]
#
# result = sum_list(my_list)
#
# print(f'сума чисел: {result}')

        # Завдання 2
        # Напишіть функцію, яка повертає найбільше число з
        # списку. Список передається як параметр.

# def max_num(numbers):
#     return max(numbers)
#
# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# result = max_num(my_list)
#
# print(f'найбільше число: {result}')

        # Завдання 3
        # Напишіть функцію, яка повертає кількість простих чисел з
        # списку. Список передається як параметр.
        # Для цього завдання вам потрібно написати функцію, яка
        # отримує число як параметр, та повертає True якщо воно
        # просте, та False в протилежному випадку.

# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
# def count_uniq_num(numbers):
#     count = 0
#     for num in numbers:
#         if is_prime(num):
#             count += 1
#     return count
#
# my_list = [1, 5, 6, 7, 11, 15, 20, 21, 29]
# print(f'Простих чисел: {count_uniq_num(my_list)}')

        # Завдання 4
        # Напишіть функцію, яка видаляє всі від’ємні числа зі
        # списку. Список передається як параметр. Функція має
        # повернути кількість видалених чисел.

# def negativ_nums(numbers):
#     count = 0
#     for num in numbers[:]:
#         if num < 0:
#             numbers.remove(num)
#             count += 1
#
#     return count
#
# my_list = [1, -5, 6, -7, -11, 15, -20, 21, 29]
# removed_num = negativ_nums(my_list)
#
# print(f'Новий список: {my_list}')
# print(f'Кількість видалених елементів: {removed_num}')

        # Завдання 5
        # Напишіть функцію, яка шукає певне число в списку.
        # Функція повинна повертати список усіх індексів цього
        # числа в списку. Якщо числа немає в списку, то потрібно
        # повернути порожній список. Список та число
        # передаються як два параметри.

# def find_index(numbers):
#     index_list = []
#     user_num = int(input('Введіть число: '))
#     numbers = numbers[:]
#     for i in range(len(numbers)):
#         if numbers[i] == user_num:
#             index_list.append(i)
#     return index_list
#
# my_list = [1, 5, 6, -7, -11, 5, -20, 21, 29]
# index_list = find_index(my_list)
# print(index_list)

        # Завдання 6
        # Напишіть функцію, рахує факторіал кожного
        # елемента списку. Результатом має бути список з
        # факторіалами.
        # Факторіалом числа n (позначають n!) називаю
        # добуток усіх чисел від 1 до n. Наприклад 6! =
        # 1*2*3*4*5*6. Якщо число від’ємне, то вважайте що
        # його факторіал рівний Nonе. Факторіал число 0 вважають
        # рівним 1

def factorial_list(numbers):
    result = []
    for num in numbers:
        if num < 0:
            result.append(None)
        else:
            factorial = 1
            for i in range(1, num + 1):
                factorial *= i
            result.append(factorial)
    return result

my_list = [1, 0, 6, -7, -11, 5, -20, 12, 13]
print(f'список з факторіалами {factorial_list(my_list)}')
