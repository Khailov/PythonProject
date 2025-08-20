from ctypes.macholib.dyld import dyld_executable_path_search
from multiprocessing.util import abstract_sockets_supported
from stringprep import b1_set
from xml.dom.minidom import ProcessingInstruction  # Завдання 1
        # Користувач вводить зарплату працівника. Якщо вона
        # менша за мінімальну(8000 грн) то вивести повідомлення
        # «Замала зарплата», інакше – «Розмір зарплати задовільний»

# salary = int(input('Введіть зарплату працівника: '))
# if salary <= 8000:
#     print('Замала зарплата')
# else:
#     print('Розмір зарплати задовільний')

        # Завдання 2
        # Користувач вводить назву дня тижня.
        # Виведіть чи це вихідний(субота, неділя) чи
        # будень(понеділок, вівторок, середа, четвер, п’ятниця)

# week_day_name = input('Введіть день тижня: ')
# if week_day_name == 'субота' or week_day_name == 'неділя':
#     print('день вихідний')
# else:
#     print('будіній день')


        # Завдання 3
        # Користувач вводить вік, виведіть назву навчального
        # закладу, куди його потрібно відправити:
        #  до 6 років – дитсадок
        #  6-11 років – початкова школа
        #  11-18 років – середня школа
        #  18-22 – університет
        #  22+ – онлайн курси

# human_age = int(input('Введіть вік людини: '))
#
# if human_age < 6:
#     print('дитсадок')
# elif human_age >= 6 and human_age < 11:
#     print('початкова школа')
# elif human_age >= 11 and human_age < 18:
#     print('середня школа')
# elif human_age >=18 and human_age < 22:
#     print('Університет')
# else:
#     print('Онлайн курси')

        # Завдання 4
        # Користувач вводить назву місяця та число. Виведіть що
        # сьогодні за день
        # Практичне завдання
        #  31 грудня – Новий рік
        #  1 січня – перший день року
        #  25 грудня – Різдво
        #  інакше – звичайний день

# date_now = input('Введіть назву місяцю та число: ')
#
# if date_now == '31 грудня':
#     print('Новий рік')
# elif date_now == '1 січня':
#     print('перший день року')
# elif date_now =='25 грудня':
#     print('Різдво')
# else:
#     print('звичайний день')

        # Завдання 5
        # Користувач вводить свій вік.
        # Якщо менше 18 років – вивести повідомлення «Надто
        # малий»
        # Інакше спитати чи є водійські права(відповідь так або ні).
        # Якщо є -- вивести повідомлення «Можна водити авто», інакше
        # – «Отримайте права»

# age = int(input('Введіть свій вік: '))
#
# if age < 18:
#     print('Надто малий')
# elif age >= 18:
#     driver_licens = input('Чи є водійські права (Так/Ні): ')
#     if driver_licens == 'Так':
#         print('Можна водити авто')
#     else:
#         print('отримайте права')

        # Завдання 7
        # Користувач вводить швидкість.
        # Якщо швидкість більша за 90км\год – спитати де саме він
        # їде: місто чи траса. Якщо в місті то повідомити про штраф,
        # якщо траса то попередження
        # Якщо швидкість менша за 20км/год – спитати скільки
        # років машині. Якщо їй більше 15 років – запропонувати
        # купити нову, інакше запропонувати поїхати на СТО
        # Інша швидкість – побажати гарної подорожі.

# speed = int(input('Яка ваша швидкість: '))
#
# if speed > 90:
#     plase = input('Ви їдете (місто/траса): ')
#     if plase == 'місто':
#         print('Штраф')
#     else:
#         print('Попередження')
# elif speed < 20:
#     car_age = int(input('Скільки років машині?: '))
#     if car_age > 15:
#         print('Купіть новий автомобіль')
#     else:
#         print('Ідьте на СТО')
# else:
#     print('Щасливої дороги')

        # Завдання 8
        # Користувач вводить температуру повітря.
        # Якщо нижче 0 – спитати чи йде сніг. Якщо йде – вивести
        # повідомлення «Снігопад», інакше – «Мороз» snowfall
        # Якщо температура більше 25 – спитати яка вологість.
        #  Якщо вологість менше 20% – «Жарко й сухо»
        #  Якщо більше 75% – «Спека й душно»
        #  Між 20% та 75% – «Комфортно для купання»
        # Якщо температура 0-10 – вивести «Прохолодно»
        # Інша температура – «Тепло»



# tempr = int(input('Введіть температуру: '))
#
# if tempr <= 0:
#     snowfall = input('Чи йде сніг (так/ні)')
#     if snowfall == 'Так':
#         print('Снігопад')
#     else:
#         print('Мороз')
# elif tempr > 0 and tempr <= 10:
#     print('Прохолодно')
# elif tempr >= 25:
#     humidity = int(input('Яка вологість?'))
#     if humidity < 20:
#         print('Жарко і сухо')
#     elif humidity > 75:
#         print('Спека й душно')
#     else:
#         print('Комфортно для купання')
# else:
#     print('Тепло')

        # Завдання 9
        # Зарплата менеджера становить 200$ + відсоток від
        # продажів:
        #  продажі до 500$ – 3%
        #  продажі від 500$ до 1000$ – 5%
        #  продажі понад 1000$ – 8%
        # Користувач вводить рівень продажів трьох менеджерів.
        # Визначте їхню зарплату, а найкращому менеджеру нарахуйте
        # премію 300 доларів


# salary = 200
#
# sales_man_1 = int(input('Введіть продажі першого менеджера: '))
# if sales_man_1 < 500:
#     total_salery_1 = salary + sales_man_1 * 0.03
# elif sales_man_1 > 1000:
#     total_salery_1 = salary + sales_man_1 * 0.08
# else:
#     total_salery_1 = salary + sales_man_1 * 0.05
#
# sales_man_2 = int(input('Введіть продажі другого менеджера: '))
# if sales_man_2 < 500:
#     total_salery_2 = salary + sales_man_2 * 0.03
# elif sales_man_2 > 1000:
#     total_salery_2 = salary + sales_man_2 * 0.08
# else:
#     total_salery_2 = salary + sales_man_2 * 0.05
#
# sales_man_3 = int(input('Введіть продажі третього менеджера: '))
# if sales_man_3 < 500:
#     total_salery_3 = salary + sales_man_3 * 0.03
# elif sales_man_3 > 1000:
#     total_salery_3 = salary + sales_man_3 * 0.08
# else:
#     total_salery_3 = salary + sales_man_3 * 0.03
#
# best_man = max(total_salery_3, total_salery_2, total_salery_1)
# if best_man == total_salery_1:
#     total_salery_1 += 300
# elif best_man == total_salery_2:
#     total_salery_2 += 300
# elif best_man == total_salery_3:
#     total_salery_3 += 300
#
# print(f'Зарплата першого менеджера: {total_salery_1}')
# print(f'Зарплата другого менеджера: {total_salery_2}')
# print(f'Зарплата третього менеджера: {total_salery_3}')

        # Завдання 10
        # Ви розробляєте програму для розрахунку вартості
        # комплексного обіду. Меню складається з трьох категорій:
        # закуска, основна страва, десерт. Залежно від вибору клієнта
        # діють певні знижки.
        # Меню:
        #  Закуски
        # o Салат – 5$
        # o Суп – 7$
        #  Основна страва
        # o Курка – 10$
        # o Риба – 12$
        #  Десерти
        # o Морозиво – 3$
        # o Фрукти – 4$
        # Запитайте користувача яку страву з кожної категорії він
        # хоче(користувач може нічого не обрати)
        # Знижки:
        #  Користувач замовив усі 3 категорії – 10%
        #  Якщо сума замовлення більше 20$ – 15%
        #  Якщо замовлено рибу та суп – десерт безкоштовно
        #  Якщо замовлено курку та салат – знижка 2$ десерт

snack = input('Введіть бажану закуску (салат/суп): ')
main_dish = input('Введіть бажану основну страву (курка/риба): ')
dessert = input('Введіть бажаний десерт страву (морозиво/фрукти): ')

if snack == 'салат':
    snack_price = 5
elif snack == 'суп':
    snack_price = 7
else:
    snack_price = 0

if main_dish == 'курка':
    main_dish_price = 10
elif main_dish == 'риба':
    main_dish_price = 12
else:
    main_dish_price = 0

if dessert == 'морозиво':
    dessert_price = 3
elif dessert == 'фрукти':
    dessert_price = 4
else:
    dessert_price = 0

total_price = snack_price + main_dish_price + dessert_price

if snack == 'суп' and main_dish == 'риба':
    total_price = main_dish_price + snack_price - dessert_price
    print(f'Ціна обіду: {total_price} $')

elif snack == 'салат' and main_dish == 'курка':
    total_price = main_dish_price + snack_price + (dessert_price - 2)
    print(f'Ціна обіду: {total_price} $')

elif total_price > 20:
    discount = total_price * 0.15
    print(f'Ціна обіду: {total_price - discount} $')

elif dessert_price != 0 and main_dish_price != 0 and snack_price != 0:
    discount = total_price * 0.1
    print(f'Ціна обіду: {total_price - discount} $')

else:
    print(f'Ціна обіду: {total_price} $')


