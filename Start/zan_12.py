# Списки
# ПОСЛІДОВНІСТЬ БУДЬ ЧОГО
#
# text = 'assfa235232'
#
# list_num = [15, 12, -8, 3]
#
# # # створення списків як називати:
# # nums
# # prises
# # ages
#
# nums = [1, 2, 3, 4]
# nums = [] # порожній список
# nums = [10] # список з одним елементом
#
# # конвертація типів даних
# age = int(input())
# age = '25' # str
# age = int(25) # int
# num = list(range(10, 20))

# simbols = list('Hello world!')
# print(simbols)

# створіть список з числами від 1 до 5 але помножте їх на 4
# [4, 8, 12, 16]
# nums = []
# for num in range(1, 5+1):
#     nums.append(num*4) # добавити елемент в кінець списку
# print(nums)
#
# # генератор списків
#
# nums = [num*4 for num in range(1,5+1)]
# print(nums)

# Індексація

# nums = [15, 20, 18, -65]
# # print(nums[0]) # 1 element
# # print(nums[2]) # третій елемент
# # print(nums[-1]) # останній елемент
# # print(nums[-3]) # третій елемент з кінця
#
# print(nums[1:3]) # другий та останній еленмент
# print(nums[:2]) # перші 2 елемента
# print(nums[-2:]) # останні два елемента
# print(nums[::-1]) # крок 1 ззаду на перед по елементам
# print(nums[::1]) # правильна послідовність з кроком

# зміни елементів за індексом

 # text = 'hello'
 # text[2] = '*' # не підтримує зміну типу даних, помилка

# nums = [15, 20, 18, 9]
# nums[0] = 0
# nums[3] += 10
# print(nums)


# збільшити кожен елемент списку на 10

# nums = [15, 20, 18, 9]
# for num in nums:
#     num += 10
#
#     print(num)
#
# for num in range(len(nums)):
#     nums[num] += 10
#
# print(nums)
#
#
#
# # Методи
# # довжина або к-сть елементів
# # len(nums)
#
# nums = [15, 20, 18, 9]
#
# # добавити елемент в кінець списку
# # nums.append(100)
#
# # добавити елемент на будь яке місце
# nums.insert(0, 100)
# print(nums)
# # видалити елемент
# nums.remove(20)
# print(nums)
#
# # видалення елементів за індексом

# nums.pop(2)
# print(nums)
#
# # перевірка наявності елементу в списку

# if 20 in nums:
#     print('20 - ok')
# else:
#     print('20 - not Ok')

# створюємо список з рівнем продаж
#
# sales = []
# for i in range(3):
#     manager_sale = int(input('Введіть продажі для менеджера: '))
#     sales.append(manager_sale)
#
#
# print(sales)
#
# # список зарплат менеджерів
# saleries = [200, 200, 200]
#
# # нарахування відсотків
# for i in range(len(saleries)):
#     # отримати рівень продаж для і-того мереджера
#     manager_sale = sales[i]
#     # відсоток
#     if manager_sale < 500:
#         percent = 3
#     elif 500 <= manager_sale < 1000:
#         percent = 5
#     else:
#         percent = 8
#
#     # змінюємо ЗП і-тому менеджеру
#
#     # saleries[i] += saleries[i]*percent/100 # або
#     saleries[i] *= 1 + percent / 100
# print(saleries)
#
# # найкращому нарахуйте премію 200$
#
# maxs_sale = max(sales)
#
# for i in range(len(saleries)):
#     # перевіряємо чи продав цей менеджер найбільше
#     if sales[i] == max_sale:
#         saleries[i] += 200
# print(saleries)

     # 5. Пошук спільних / різних елементів
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = list(set(a) & set(b))  # спільні
only_in_a = list(set(a) - set(b))  # лише в a
only_in_b = list(set(b) - set(a))  # лише в b

print("Спільні:", common)
print("Тільки в a:", only_in_a)
print("Тільки в b:", only_in_b)

# a = [1, 2, 3]
# b = [1, 4, 2]
#
# for x, y in zip(a, b):
#     print(f"{x} vs {y} => {'рівні' if x == y else 'різні'}")


# a = [1, 2, 2, 3]
# b = [3, 1, 2]
#
# print(set(a) == set(b))