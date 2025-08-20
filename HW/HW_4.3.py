         # Завдання 1
        # Напишіть програму для роботи онлайн магазину.
        # Товари:
        #  подушка – 450 грн
        #  ковдра – 1200 грн
        #  лампа – 500 грн
        #  брелок – 60 грн
        # Меню:
        #  додати товар
        #  видалити товар
        #  очистити кошик
        #  показати суму покупки
        #  вихід
        # В залежності від вибору користувача, програма просить
        # ввести назву товару та його кількість.

pillow_price = 450
blanket_price = 1200
lamp_price = 500
keychain_price = 60
total_price = 0
amount = 0
total_pillow = 0
total_blanket = 0
total_lamp = 0
total_keychain = 0

while True:
    print('Перелік дій:')
    print('1. Додати товар')
    print('2. Видалити товар')
    print('3. Очистити кошик')
    print('4. Показати суму покупки')
    print('5. Вихід')
    user_choice = int(input('Зробіть свій вибір: '))

    if user_choice < 1 or user_choice > 5:
        print()
        print('Не вірний вибір')
        print()
        continue

    total_price = total_pillow + total_blanket + total_lamp + total_keychain
    if user_choice == 1:
        item = input('Вкажіть назву товару: ')
        amount = int(input('Вкажіть к-сть: '))

        if item == 'подушка':
            total_pillow += pillow_price * amount
        elif item == 'ковдра':
            total_blanket += blanket_price * amount
        elif item == 'лампа':
            total_lamp  += lamp_price * amount
        elif item == 'брелок':
            total_keychain += keychain_price * amount

    elif user_choice == 2:
        item = input('Вкажіть назву товару: ')
        amount = int(input('Вкажіть к-сть: '))

        if item == 'подушка':
            total_pillow -= pillow_price * amount
        elif item == 'ковдра':
            total_blanket -= blanket_price * amount
        elif item == 'лампа':
            total_lamp  -= lamp_price * amount
        elif item == 'брелок':
            total_keychain -= keychain_price * amount

    elif user_choice == 3:
        total_pillow = 0
        total_blanket = 0
        total_lamp = 0
        total_keychain = 0

    elif user_choice == 4:
        print()
        print(f'Сума покупки {total_price} грн.')
        print()

    else:
         break






