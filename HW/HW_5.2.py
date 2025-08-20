        # Завдання 1
        # Користувач вводить слово та індекс. Замініть символ під
        # цим індексом на *. Скористайтесь зрізами
        # Приклади:
        # hello 1 – h*llo
        # hello 2 – he*lo

word = input('Введіть слово: ')
index_in = int(input('Введіть індекс: '))
sym_change = '*'

new_word = word[:index_in] + sym_change + word[index_in+1:]

print(new_word)


        # Завдання 2
        # Користувач вводить слово. Зробіть першу та останню
        # літеру великою.

word = input('Введіть слово: ')
first_letter = word[:1]
last_letter = word[-1:]
print(first_letter.upper() + word[1:-1] + last_letter.upper())

        # Завдання 3
        # Користувач вводить слова, поки не введе END. Виведіть в
        # кінці ті слова, які починаються і закінчуються на одну і ту
        # саму літеру.
        # Приклади: око, дід, Ротор, Ангора

res = []
while True:
    word = input('Введіть слово: ')

    if word == 'END':
        break
    elif word[:1] == word[-1:]:
        if word.islower():
            res.append(word)
        else:
            new_word = word.lower() # Ця історія не працює (
            res.append(new_word)
        continue
print(res)