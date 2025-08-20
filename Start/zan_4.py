# умови

# bool -- True , False
a = 1
b = 2

# логічні операції

# print('a > b', a > b)
# print('a < b', a < b)
# print('a = b', a == b) # рівні між собою
# print('a  не дорівнює b', a != b) # не рівні !=
# print('a >= b', a >= b) # більше або дорівнює
# print('a <= b', a <= b) # менше або дорівнює

# if else Людина повнолітня?
# age_1 = 18
# if age_1 >= 18:
#     print("Код з If")
#     print('Умова виконалась')
#     print('Людина повнолітня')
# # блок else виконується коли умова False
# else:
#     print('Код з Else')
#     print('людина неповнолітня')
#
# print('and')

# Користувач вводить свій вік та ціну покупки
# Дітям до 12 років знижка 10%
# введення даних, всім іншим 5 %

# age = int(input('Введіть вік: '))
# cost = float(input('Введіть ціну покупки: '))
# percent1 = 0.1 # для дітей знижка до 12р
# percent2 = 0.05 # для інших знижка
# # знижка дітям до 12 років
# if age <= 12:
#     discount = cost * percent1
#     cost = cost - discount
# else:
#     discount = cost * percent2
#     cost = cost - discount
# print(f'до споати {cost: .2f} Грн.')

# БАгато умов
# користувач вводить слово українською, виведіть переклад англійською
# Розгляньте декілька слів

word_ukr = input('Введіть слово: ')

if word_ukr == 'привіт': # умова 1
    print('Hello')

elif word_ukr == 'кіт': # умова номер 2
    print('cat')

elif word_ukr == 'яблоко': # умова номер 3
    print('apple')

elif word_ukr == 'пес': # умова номер 4
    print('dog')

else:
    print('невідоме слово')


