             # Завдання 1
            # Напишіть функцію, яка отримує ім’я студента та
            # виводить повідомлення:
            # «You are welcome, [студент]»
            # За замовчуванням, має бути ваше ім’я



# def hello_message(default_name='Євген'):
#     name = input("Введіть ім'я студента (або натисніть Enter): ")
#
#     if not name:
#         name = default_name
#     print(f"You are welcome, {name}")
#
# hello_message()

            # Завдання 2
            # Напишіть функцію, яка отримує два числа як
            # параметр та тип операції, що з ними можна зробити:
            #  Якщо він add, то поверніть суму чисел
            #  Якщо diff, то поверніть різницю чисел
            #  Якщо mult, то поверніть добуток чисел
            #  Якщо щось інше, виведіть інформацію про помилку
            # За замовчуванням add

def num_operation(num1, num2, default_operation='add'):
    operation = input('Введіть бажану операцію (Enter - сума чисел): ')
    operation_list = ('add', 'diff', 'mult')

    if not operation or operation == 'add':
        operation = default_operation
        result = num1 + num2
        print(f'Cума чисел = {result}')
        return

    if operation == 'mult':
        result = num1 * num2
        print(f'Добуток чисел = {result}')
        return

    if operation == 'diff':
        result = num1 - num2
        print(f'Різниця чисел = {result}')
        return

    if operation not in operation_list:
        print('Введено невірні дані')


num_operation(1, 2)

            # Завдання 3
            # Напишіть функцію, яка отримує назву свята та імена
            # декількох гостей. Виведіть кожному гостю
            # повідомлення:
            # «[ім’я], you are invited to [назва свята]»
            # Якщо гостей немає, потрібно вивести повідомлення:
            # «No guests»

# def invite_guests(holiday, guests_list):
#
#     if not guests_list:
#         print("No guests")
#         return
#
#     for guest in guests_list:
#         print(f"{guest}, you are invited to {holiday}")
#
# invite_guests('New Year', ['Oleg', 'Igor', 'Maria'])
# invite_guests("Christmas", [])
