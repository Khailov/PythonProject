# ітерація(iteration) -- одне коло в циклі

# for i in range(5):
#     print(f"Ітерація №{i}")

# ітерований об'єкт(iterable) -- те що можна помісти в
# цикл for -- range, list, str, ...

# break -- зупинити всі ітерації
# continue -- перейти на нову ітерацію

# список в циклі for -- проблеми
# nums = [1, 2, 3, 4]
# for num in nums:
#     print(num)
#
# # кількість елементів у списку не міняється
# for i in range(len(nums)):
#     nums[i] += 10
#     print(nums[i])

# нескінченний список
# nums = [1, 2]
# new_nums = []
#
# for num in nums:
#     print(num)
#     new_nums.append(3)


# видалити всі від'ємні числа зі списку
nums = [1, 2, -3, -4, -5, -6, -7, -8]

# for num in nums:
#     if num < 0:
#         nums.remove(num)
#
# print(nums)

# for i in range(len(nums)):
#     print(nums, i)
#     if nums[i] < 0:
#         nums.pop(i) # видалити елемент з індексом і
#
# print(nums)

# # як правильно
# nums = [1, 2, -3, -4, -5, 6, -7, -8]
# new_nums = []
#
# for num in nums:
#     if num >= 0:
#         new_nums.append(num)
#
# #nums = new_nums
# print(new_nums)

# # змінювальні типи даних
#
# # змінювальні типи даних -- list, set, dict
# # незмінювальні типи даних -- int, float, str, tuple
#
# nums1 = [1, 2, 3, 4, 5]
# nums2 = nums1.copy()  # створення копії
#
# print(nums1 == nums2)
# print(nums1 is nums2)
#
# nums1[1] += 100
# nums2.append(-10)
#
# print(nums1 == nums2)
# print(nums1 is nums2)
#
#
# print(nums1)
# print(nums2)

# # теж саме з незмінювальним типом
# num1 = 10
# num2 = num1
#
# print(num1 == num2)  # чи однакові num1 та num2
# print(num1 is num2)  # чи одна і та сама ділянка пам'яті
#
# num2 += 100
#
# print(num1 == num2)  # чи однакові num1 та num2
# print(num1 is num2)  # чи одна і та сама ділянка пам'яті
#
# print(num1)
# print(num2)







# Реалізуйте гру "Шибениця".
# Гра працює так:
#
# Гравець повинен вгадати загадане слово по буквах.
# На початку гри загадане слово замінюється на підкреслення
# (наприклад, ____ для слова "code").

# Гравець вводить одну букву за раз:
# Якщо буква є в слові, вона відкривається у відповідних позиціях
#
# Реалізуйте такий функціонал:
# * Користувачу показується слово
#     з символами _ та відгаданими буквами
#
# * Якщо користувач ввів не букву,
#     виводиться відповідне повідомлення
#
# * Якщо користувач ввів використану букву,
#     виводиться відповідне повідомлення.

# secret_word = "wikipedia"
# count_lives = 7  # кількість спроб на невгадування
# used_letters = []
# showing_symbols = ['_'] * len(secret_word)
#
# while True:
#     print(f"У вас залишилось {count_lives} спроб помилитись")
#     user_letter = input('Введіть літеру: ').lower()
#
#     # чи це літера
#     if not user_letter.isalpha() or len(user_letter) != 1:
#         print("Це не літера")
#         continue
#
#     # чи була літера введена раніше
#     if user_letter in used_letters:
#         print("Ця літера вже була раніше")
#         continue
#
#     # добавляємо літеру до списку використаних
#     used_letters.append(user_letter)
#
#     # перевіряємо чи є літера у слові
#     if user_letter not in secret_word:
#         print(f"літери {user_letter} в слові немає")
#         count_lives -= 1
#
#     # чи закінчились спроби
#     if count_lives == 0:
#         print('Ви витратили усі спроби')
#         print(f'Загадане слово -- {secret_word}')
#         break
#
#     # перевіряємо чи є ця літера у слові
#     for i in range(len(secret_word)):
#         if secret_word[i] == user_letter:
#             showing_symbols[i] = user_letter
#
#     # чи вгадали слово
#     if ''.join(showing_symbols) == secret_word:
#         print("Ви вгадали слово")
#         print(secret_word)
#         break
#
#     # вивід результату
#     text = ''.join(showing_symbols)
#     print(text)



# інший спосіб працювати з count_lives

secret_word = "wikipedia"
count_lives = 7  # кількість спроб на невгадування
used_letters = []
showing_symbols = ['_'] * len(secret_word)

while True:
    print(f"У вас залишилось {count_lives} спроб помилитись")
    user_letter = input('Введіть літеру: ').lower()

    # чи це літера
    if not user_letter.isalpha() or len(user_letter) != 1:
        print("Це не літера")
        continue

    # чи була літера введена раніше
    if user_letter in used_letters:
        print("Ця літера вже була раніше")
        continue

    # добавляємо літеру до списку використаних
    used_letters.append(user_letter)

    is_found = False  # чи вдалось знайти літеру у secret_word

    # перевіряємо чи є ця літера у слові
    for i in range(len(secret_word)):
        if secret_word[i] == user_letter:
            showing_symbols[i] = user_letter
            is_found = True

    # перевіряємо чи є літера у слові
    if not is_found:
        print(f"літери {user_letter} в слові немає")
        count_lives -= 1

    # чи закінчились спроби
    if count_lives == 0:
        print('Ви витратили усі спроби')
        print(f'Загадане слово -- {secret_word}')
        break

    # чи вгадали слово
    if ''.join(showing_symbols) == secret_word:
        print("Ви вгадали слово")
        print(secret_word)
        break

    # вивід результату
    text = ''.join(showing_symbols)
    print(text)
