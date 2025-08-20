             # Завдання 1
            # Напишіть функцію, яка відображає наступний текст:
            # “Don’t let the noise of others’ opinions
            # drown out your own inner voice.”
            # Steve Jobs

# def clause():
#     print('“Don’t let the noise of others’ opinions\n'
#           ' drown out your own inner voice.”')
#     print(f'{' '*30}Steve Jobs')
#
# clause()
#
#         # Завдання 2
#         # Напишіть функцію, яка отримує два числа та відображає
#         # усі парні числа між ними
#
# def even_nums(num1, num2, is_even):
#     for num in range(num1, num2):
#         if num % 2 == 0:
#             print(num)
#
# even_nums(1, 10, True)

        # Завдання 3
        # Напишіть функцію, яка відображає числа діапазону в
        # зростаючому або спадаючому порядку.
        # Функція отримує 3 аргументи: межі діапазону та булеву
        # змінну:
        #  якщо вона True – порядок зростаючий
        #  якщо вона False – порядок спадаючий


# def nums_range(num1, num2, bull):
#     if bull:
#         for num in range(num1, num2):
#             print(num, end=' ')
#     else:
#         for num in range(num2, num1-1, -1):
#             print(num, end=' ')
# nums_range(1, 10, False)

        # Завдання 4
        # Напишіть функцію, яка повертає найбільше серед 4-ох
        # чисел. Числа передаються як параметри.

# def max_nums(a, b, c, d):
#     max_num = max(a, b, c, d)
#     print(max_num)
#
# a = int(input('перше число:'))
# b = int(input('друге число:'))
# c = int(input('третє число:'))
# d = int(input('четверте число'))
#
# max_nums(a, b, c, d)

        # Завдання 5
        # Напишіть функцію, яка обчислює суму чисел в певному
        # діапазоні. Межі діапазону передаються як параметри.
        # Якщо межі неправильні(наприклад числа від 10 до 5) то
        # поміняйте їх місцями.

def nums_summ(start, end):
    summ = 0
    if start <= end:

        for num in range(start, end+1):
            summ += num
        print(f'Cума чисел в діапазоні {summ}')

    else:
        for num in range(end, start+1):
            summ += num
        print(f'Cума чисел в діапазоні {summ}')
start = int(input('Вкажіть початок діапазону: '))
end = int(input('Вкажіть кінець діапазону: '))

nums_summ(start, end)

