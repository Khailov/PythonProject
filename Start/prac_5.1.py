        # Завдання 1
        # Користувач вводить рядок та символ. Порахуйте скільки
        # разів цей символ зустрічається в рядку.
        # Зробіть двома способами: з методом count та з циклом for
        # Приклад: в «it is amazing» символ «і» зустрічається 3 рази

# text = input('Введіть рядок: ')
# user_symb = input('Введіть символ: ')
#
# result = text.count(user_symb)
# print(result)
#
# count_symb = 0
# for symb in text:
#     if symb == user_symb:
#         count_symb += 1
# print(count_symb)


        # Завдання 3
        # Користувач вводить текст та слово.Порахуйте скільки разів це
        # слово зустрічається в тексті.

# text = input('Введіть рядок: ')
# user_word = input('Введіть слово: ')
#
# word_count = text.count(user_word)
# print(word_count)

        # Завдання 4
        # Користувач вводить текст. Порахуйте скільки в ньому
        # літер та цифр.

# text = input('Введіть рядок: ')
# count_l = 0
# count_d = 0
# for later in text:
#     if later.isdigit():
#         count_d += 1
#     elif later.isalpha():
#         count_l += 1
# print(f'Літер {count_l}')
# print(f'Цифр  {count_d}')


        # Завдання 5
        # Користувач вводить текст, слово для пошуку та слово для
        # заміни. Зробіть заміну одного слова на інше.

# text = input('Введіть текст: ')
# word = input('Введіть слово: ')
#
# if text.count(word):
#     change_word = input('Слово для заміни: ')
#     new_text = text.replace(word, change_word)
#     print(new_text)
# else:
#     print('слово відсутнє')

        # Завдання 6
        # Користувач вводить пароль поки не введе його правильно.
        # Правильний пароль має:
        #  Бути довшим за 8 символів
        #  Містити хоча б одну цифру
        #  Містити хоча б одну літеру


while True:
    password = input('Введіть пароль: ')
    long_text = len(password)
    if long_text < 8:
        print('має бути довшим за 8 символів')
    elif password.isalpha():
        print('має містити хоча б одну цифру')
    elif password.isdigit():
        print('має містити хоча б одну літеру')
    else:
        print('пароль введено вірно')
        break
