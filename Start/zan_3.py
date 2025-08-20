# # Введення даних
# price_cup = input("Введіть ціну однієї кружки: ")
# count_cup = input("Введіть к-сть кружок: ")
#
# price_cup = float(price_cup) # ціна може бути дробова
# count_cup = int(count_cup)
#
# # основна програма
# total_price = count_cup * price_cup
#
# # виведення результатів
# print(f'ціна покупки {total_price} грн.')
#
# # інший спосіб
# print(f'ціна покупки {count_cup * price_cup} грн.')

# та сама програма, тільки по іншому, не по PET8(
# a=input("Введіть ціну однієї кружки: ")
# b=input("Введіть к-сть кружок: ")
# c=float(a) # ціна може бути дробова
# d=int(b)
# f=c*d
# print(f'ціна покупки {f} грн.')

# функції
# min - функція, яка рахує мінімальне число
# round - функція округлення доробового числа
# print - фунція виводу результату

# знайти найменше серед чисел 4,2,7
# min_num = min(4, 7, 2)
# print(min_num)
# # округлити число 12,37
# # round(12.57)
# # res =
# res = round(12.57)
# print(res)
# # вивести на екран "яблуко" "банан"
# print("яблуко, банан")

# знайти найбільше з чисел 1, 2, 10, 7
# maks = max(1, 2, 10, 7)
# print(maks)

# apple_count = input("Введіть кількість яблок: ")
# apple_count = int(apple_count)
# pie_count = apple_count // 4
#
# print(f'ви можете спекти {pie_count} пирогів')

# ВИведіть залишо яблок
# apple_count = input("Введіть кількість яблок: ")
# apple_count = int(apple_count)
#
# apples_per_pie = 4
#
# pie_count = apple_count // apples_per_pie
# unused_apples = apple_count % apples_per_pie
# print(f'ви можете спекти {pie_count} пирогів.') # ділення націло
# print(f'залишиться яблок {unused_apples} шт.') # залишок від ділення

student_score = int(input('введіть оцінку учня: '))
max_score = int(input('введіть максимальну оцінку: '))
percent = student_score / max_score * 100
# звичайний варіант
print(f'відсоток правильних відповідей -- {percent} %')
# один знак після коми
print(f'відсоток правильних відповідей -- {percent: .1f} %')




