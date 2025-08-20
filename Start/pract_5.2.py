        # Завдання 1
        # Користувач вводить рядок та індекс. Виведіть символ під
        # цим індексом. Якщо індекс завеликий, виведіть інформацію
        # про помилку.


# text_in = input('Введіть рядок: ')
# length = len(text_in)
# index_need = int(input('Введіть індекс: '))
#
# if length > index_need:
#     for sym in range(length):
#         sym = text_in[index_need]
#         print(sym)
#         break
# else:
#     print('Індекс не знайдено')

        # Завдання 2
        # Користувач вводить рядок та два індекси. Виведіть зріз
        # рядка.

# text_in = input('Введіть рядок: ')
# index_one = int(input('Введіть індекс 1: '))
# index_two = int(input('Введіть індекс 2: '))
# print(f'Зріз рядка: {text_in[index_one:index_two+1]}')


        # Завдання 3
        # Користувач вводить рядок та число n. Виведіть перші n
        # символів. Також виведіть останні n символів.

# text_in = input('Введіть рядок: ')
# num = int(input('Введіть значення n: '))
# print(f'Перші n символів: {text_in[:num]}')
# print(f'Останні n символів: {text_in[-num:]}')

        # Завдання 4
        # Користувач вводить рядок. Перевірте чи це
        # речення(закінчується на .!?)

# text_in = input('Введіть рядок: ')
#
# for i in range(len(text_in)):
#     sym = text_in[i]
#     if text_in[-1:] == '!' or text_in[-1:] == '.' or text_in[-1:] == '?':
#         print('Це речення')
#         break
#     else:
#         print('Це не речення')
#         break

        # Завдання 5
        # Користувач вводить рядок. Перевірте чи перший символ –
        # це велика літера.


# text_in = input('Введіть рядок: ')
# first_sym = text_in[:1]
#
# if first_sym.isupper():
#     print('Літера велика')
# else:
#     print('Літера маленька')


        # Завдання 6
        # Практичне завдання
        # Користувач вводить рядок. Перевірте чи це
        # паліндром(читається задом наперед так само).
        # Приклади: Кіт утік, око, потоп

# text_in = input('Введіть рядок: ')
# text_forvard = text_in[:]
# text_back = text_in[::-1]
#
# if text_back == text_forvard:
#     print('Паліндром')
# else:
#     print('Не паліндром')

        # Завдання 7
        # Користувач вводить рядок та символ. Виведіть індекс
        # цього символу.


text_in = input('Введіть рядок: ')
sym_in = input('Введіть символ: ')

index = text_in.index(sym_in)
print(index)

