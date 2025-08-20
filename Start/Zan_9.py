# Програма для виведення таблиці співвідношення температур
# print('цельсія  фаренгейти  кельвін')
# for celcius in range(0, 101, 10):
#     far = celcius * 1.8 + 32
#     kelvin = 273.15 +celcius
#
#     print(f' {celcius:^3}     {far:^5}        {kelvin}')


# ПОчатковий внесок в банк 1000
# користувач вводить відсоток і рахуємо депозит

# rjhbcnedfx вводить відсоток
# while True:
#     percent = int(input('Введіть відсоток від 0 до 25:  '))
#     # if percent > 0 and percent < 25:
#     #     break
#     # Другий варіант:
#     if 0 < percent <25:
#         break
#
# balance = 1000
# target_balance = 1100
# month_count = 0
#
# while True:
#     month_count += 1
#     balance += percent / 100 * balance
#
#     if balance > target_balance:
#         break
#
# print(f'Місяці {month_count}')
# print(f'Баланс {balance}')
#
# # Теж саме тільки з циклом for:
#
# for month_count in range(1, 1000000000):
#     balance += percent / 100 * balance
#
#     if balance > target_balance:
#         break
#
# print(f'Місяці {month_count}')
# print(f'Баланс {balance}')

        # Конвертер валют
usd_kurs = 42.00
eur_kurs = 44.00
en_kurs = 0.1

while True:
# Меню
    print('Оберіть одну з команд')
    print('1. USD')
    print('2. EUR')
    print('3. JEN')
    print('4. вихід')
# користувач робить вибір
    choice = int(input('зробіть свій вибір: '))
    if choice == 4:
        print('кінець')
        break
    uah = float(input('Введіть суму в грн.: '))
    if uah < 0:
        print('Сума введена невірно')
        continue
    # Обробка вибору
    if choice == 1:
        usd = uah / usd_kurs
        print(f'{uah} гривень {usd: .2f} долларів')
    elif choice == 2:
        eur = uah / eur_kurs
        print(f'{uah} гривень {eur: .2f} євро')
    elif choice == 3:
        en = uah / en_kurs
        print(f'{uah} гривень {en: .2f} єни')
    else:
        print('Введено не те що треба')
