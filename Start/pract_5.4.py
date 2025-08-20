        # Завдання 1
        # Створіть список кольорів [“black”, “yellow”, “blue”]
        #  Виведіть усі кольори
        #  Виведіть кольори які починаються на b
        #  Виведіть кольори де більше 5-ти літер
        #  Добавте кольори red, green, purple
        #  Зробіть усі слова в списку upper
        #  Видаліть blue
        #  Відсортуйте список в алфавітному порядку
        #  У списку що вийшов виведіть елементи у форматі:
        # 1. колір
        # 2. колір
        # …

color_list = ['black', 'yellow', 'blue']
text = ', '.join(color_list)
print(text)
print()

for word in color_list:
    if word[0] == 'b':
        print(word)
        print()

for word in color_list:
    if len(word) > 5:
        print(word)
        print()

color_list.append('red')
color_list.append('green')
color_list.append('purple')
print(color_list)


for i in range(len(color_list)):
    color = color_list[i]
    color_list[i] = color.upper()
print(color_list)
#
if 'BLUE' in color_list:
    color_list.remove('BLUE')
print(color_list)

color_list.sort()
print(color_list)

for i in range(len(color_list)):
    color = color_list[i]
    print(f'{i+1} -- {color}')

        # Завдання 2
        # Користувач вводить слова через пропуск. Потрібно до
        # кожного слова добавити ** на початку та в кінці і вивести
        # результат через кому.
        # Приклад: **яблуко**, **груша**, **персик**