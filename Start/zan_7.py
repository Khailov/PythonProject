# Цикли
# 1. цикли з умовою
# 2. цикли перебору варіанитів
# почнемо з №2

# варіант з числами (з діапазонами)
# Задача - вивести всі числа між 1 та 10

# range(1, 10) # вказуємо діапазон від 1 до 10
# print()

# цикл for
# for num in range(10, 20): #всі цифри з діапазоку до 9
#     print(f'число з циклу {num}')

# range (stop) всі числа від 0 до stop-1 (число) але не включно
# for num in range(21) # повний діапазон 1 - 20

# range(start, stop, step)  step це крок
# for num in range(1, 10, 4):
#     print(num)
# відємний діапазон
# for num in range(20, 10, -1):
#      print(num)

# користувач вводить почато і кінець діапазону, вивести всі числа цього діапазону
# start = int(input('введіть початок діапазону: '))
# stop = int(input('введіть кінець діапазону: '))
# for user_num in range(start, stop+1):
#     print(user_num)

    # порахувати к-сть чисел діапазону
# start = int(input('введіть початок діапазону: '))
# stop = int(input('введіть кінець діапазону: '))
# # лічильник чисел
# counter = 0
#
# for num in range(start, stop+1):
#     counter +=1
# print(counter)

# порахувати суму чисел
# start = int(input('введіть початок діапазону: '))
# stop = int(input('введіть кінець діапазону: '))
# counter = 0
# total = 0
# for num in range(start, stop+1):
#     counter +=1
#     total += num
# print(counter)
# print(total)

# користувач вводить почато і кінець діапазону, вивести числа більші за 5
start = int(input('введіть початок діапазону: '))
stop = int(input('введіть кінець діапазону: '))

for num in range(start, stop+1):
    if num > 5:
        print(f'більше 5 {num}')
    else:
        print(f'менше 5 {num}')