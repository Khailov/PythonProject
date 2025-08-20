from codecs import namereplace_errors  # Завдання 1
        # Створіть 2 списки чисел.
        # Створіть на їх основі створіть списки з
        #  Усіма числами з обох списків
        #  Усіма числами з обох списків, але без повторень
        #  Спільними числами для двох списків
        #  Числа які є в першому, але немає в другому

list_one = [1, 2, 3, 4, 5, 6, 7]
list_two = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
new_list = list_one + list_two
print(f'Всі числа: {new_list}')

new_list_uniq = []
for num in new_list:
    if num not in new_list_uniq:
        new_list_uniq.append(num)
print(f'Унікальні числа без повторів: {new_list_uniq}')

common_num = []
for num in new_list:
    if num in list_one and num in list_two:
        common_num.append(num)
print(f'Однакові числа списків: {common_num}')

list_one_uniq = []
list_two_uniq = []

for num in new_list:
    if num not in list_one:
        list_two_uniq.append(num)
    elif num not in list_two:
        list_one_uniq.append(num)
print(f'Унікальні числа першого списку: {list_one_uniq}')
print(f'Унікальні числа другого списку: {list_two_uniq}')









