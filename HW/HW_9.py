        # Завдання 1
        # Користувач вводить рядок англійською мовою. Порахуйте
        # скільки в ньому голосних літер(aeuio)

text = input('Введіть текст англійською: ')
count_later = 0
vowels = 'aeuio'

for sym in text:
    if sym in vowels:
        count_later +=1
print(count_later)

        # Завдання 2
        # Користувач вводить текст.
        # Після чого запускається цикл і користувач вводить певне
        # слово. Треба це слово в тексті замінити на верхній регістр.
        # Цикл закінчується коли введено EXIT

text = input('Введіть текст: ')

while True:
    word_change = input('Введіть слово для заміни (EXIT - вихід): ')
    if word_change in text:
        new_text = text.replace(word_change, word_change.upper())
        text = new_text
        print(new_text)

    elif word_change == 'EXIT':
        print(new_text)
        break

        # Завдання 3
        # Користувач вводить текст. Порахуйте скільки в ньому
        # речень
text = input('Введіть текст: ')
count_mark = 0
mark = '.!?'

for sym in text:
    if sym in mark:
        count_mark +=1
print(count_mark)
