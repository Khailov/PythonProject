        # Користувач вводить номер місяцю (від 1-12)
        # Введіть назву місяцю
        # Користувач зав\мовляє морозиво
        # яке морозиво (1 кулька мор. коштує 20 грн.,
        # можна купити сироп (карамель - 5 грн., шоколад - 4грн.)
        # Якщо замовили більше ніж 3 кульки та з сиропом (знижка 10%)


# amount_ice_cream = int(input('Введіть кількість кульок морозива '))
# total = amount_ice_cream * 20
#
# # питаємо чи потрібен сироп
# # syrop_type = input('який сироп ви хочете? якщо не хочете, то введіть "не хочу"')
# syrop_choice = input('Чи хочете ви сироп? (так/ні)')
# if syrop_choice == 'так':
#     syrop_type = input('який сироп ви хочете? (карамельний/шоколадний) ')
# # ціна за сироп
#     if syrop_type == 'карамельний':
#         total = total + 5
#     elif syrop_type == 'шоколадний':
#         total = total + 4
# if amount_ice_cream > 3 and syrop_choice == 'так':
#     discount  = 0.1 * total
#     total -= discount
# print(f' З вас {total}')

            #   варіант з None
# amount_ice_cream = int(input("Введіть скільки кульок морозива: "))
#
# syrop_choice = input("чи хочете ви сироп? (так або ні) ")
#
# if syrop_choice == 'так':
#     # уточнюємо який саме сироп вона хоче
#     syrop_type = input('Який саме сироп ви хочете?(карамельний або шоколадний) ')
# else:
#     syrop_type = None # людина не обрала жодного сиропу
#
#
# # ціна кульок морозива
#
# total = amount_ice_cream * 20
#
# # ціна за сироп
# if syrop_type == 'карамельний':
#     total = total + 5
# elif syrop_type == 'шоколадний':
#     total = total + 4
#
# # Якщо замовили більше 3 кульки та
# # з сиропом(один будь який) -- знижка 10%
#
# if amount_ice_cream > 3 and syrop_type != None:
#     discount = 0.1 * total
#     total = total - discount
#
# # Якщо замовили більше 2 кульки та
# # з шоколадним сиропом
#
# if amount_ice_cream > 2 and syrop_type == 'шоколадний':
#     print()
#
# # Якщо замовили більше 5 кульки та
# # без сиропу
#
# if amount_ice_cream > 5 and syrop_type == None:
#     print()




# самоприсвоювання

# amount_item = int(input('Введіть к-сть товару: '))
# price_item = int(input('ціна заодиницю: '))
# percent = int(input('Процент знижки: '))
#
# total = amount_item * price_item
#
# discount = total * (percent / 100)
# # total = total - discount # або так:
# total -= discount

            # Завдання 6
            # Користувач вводить назву товару. Програма повинна
            # вивести на екран одну з двох фраз: «Дозволено до продажу»
            # або «Заборонено до продажу». Зробіть додаткові перевірки в
            # залежності від товару:
            # Якщо це алкоголь або тютюн то спитайте його вік і
            # перевірте чи він повнолітній.
            # Якщо це ліки, спитайте чи є рецепт від лікаря.
            # # Інші товари дозволено купувати усім

    # введіть назву товару
# prodact_type = input('Введіть тип товару: ')
#
# if prodact_type == 'алкоголь' or prodact_type == 'тютюн':
#     age = int(input('Введіть вік: '))
#     if age >= 18:
#         print('Дозволено до продажу')
#     else:
#         print('Заборонено до продажу')
# elif prodact_type == 'ліки':
#     heve_recipe = input('чи є рецепт лікаря? ')
#     if heve_recipe == 'так':
#         print('Дозволени')
#     else:
#         print('не дозволено')
# else:
#     print("дозволено до продажу")



