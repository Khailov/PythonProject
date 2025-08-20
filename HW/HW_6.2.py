        # Завдання 1
        # Напишіть функцію, яка повертає добуток чисел з списку.
        # Список передається як параметр.

# def result_product(numbers):
#     prodact = 1
#     for i in range(len(numbers)):
#         prodact *= numbers[i]
#     return prodact
#
# my_list = [1, 2, 3, 4, 5, 6, 7, 8]
# prodact = result_product(my_list)
# print(prodact)


        # Завдання 2
        # Напишіть функцію, яка повертає найменше число з
        # списку.

# def min_num(numbers):
#     return min(numbers)
#
# my_list = [1, 5, 6, 7, 11, 15, 20, 21, -29]
#
# result = min_num(my_list)
#
# print(f'найменше число: {result}')

        # Завдання 3
        # Напишіть функцію, яка повертає кількість парних
        # чисел з списку. Список передається як параметр.

# def even_nums(numbers):
#     even_count = 0
#     for num in numbers:
#         if num % 2 == 0:
#             even_count += 1
#     return even_count
#
# my_list = [1, 5, 6, 7, 12, 15, 20, 21, -29]
# even_count = even_nums(my_list)
# print(f'парних чисел: {even_count}')

        # Завдання 4
        # Напишіть функцію, яка видаляє з списку певне число.
        # Якщо число повторюється, то треба видалити всі входження.
        # Функція повинна повернути кількість видалених елементів.
        # Список та число передаються як параметри.

# def uniq_nums(numbers):
#     count = 0
#     uniq = int(input('Вкажіть число: '))
#     for num in numbers[:]:
#         if num == uniq:
#             numbers.remove(num)
#             count += 1
#     return count
#
# my_list = [1, 5, 6, 7, 5, 15, 20, 21, 29]
# removed_num = uniq_nums(my_list)
# print(f'К-сть видалених елементів: {removed_num}')
# print(f'Новий список: {my_list}')

        # Завдання 5
        # Напишіть функцію, яка отримує два списи як параметри.
        # Функція повинна об’єднати списки та повернути результат.
        # Наприклад, якщо функція отримує списки [1, 2, 3] та [3, 4]
        # то результатом має бути список [1, 2, 3, 3, 4]

# def union_list(list1, list2):
#     return list1 + list2
#
# list1 = [1, 2, 5, 8]
# list2 = [13, 16, 18]
#
# result = union_list(list1, list2)
# print(result)

        # Завдання 6
        # Напишіть функцію, яка підносить кожен елемент списку
        # до степеня. Результатом має бути список з степенями всіх
        # чисел. Список та показник степеня передаються як параметри

def power_nums(numbers):
    power_list = []
    n = int(input('Введіть степень: '))
    for i in range(len(numbers)):
        power_list.append(numbers[i] ** n)
    return power_list

my_list = [1, 5, 6, 7, 5, 15, 20, 21, 29]
result = power_nums(my_list)
print(result)

