# рядки (str, тексти , послідовність символів




# text = 'Hello, world!'
# # багаторядковий текст
# text = """Привіт
# Як
# справи
# """
# print(text)

# Символи
# symbols = 'dfgd_GDKS_1234!@#$%$*_ пропуск '

# лапки, як символи
# text = 'ім\'я'
# символ переходу на новий  рядок \n
# text = 'hello, how\n are you?'
# print(text)

# Операції з рядками
# об"єднання
# world1 = 'Привіт'
# world2 = 'як'
# world3= 'справи'
# text = world1 + ' ' + world2 + ' ' + world3
# print(text)

# дублювання
# word = 'hello'
# text = word*5
# print(text)

# str в циклі for

# text = 'hello, world'
# for symbol in text:
#     print(symbol)
#
# for symbol in 'abcd':
#     print(symbol)

# операції
# довжина рядка, к-сть символів

# text = 'abcdwerwerwer'
# num_symbols = len(text) # полюбе int
# print(num_symbols)

# методи
# <назва змінної>.<назва методу>()
#порахувати к-сть символу слова
# text = 'hello'
# res = text.count('l')
# print(res)

# регістр
# text = 'a big RED fox is eating 23 red apples!!!!!'
# # нижній регістр text.lower()
# lower_text = text.lower() #душки обовязково
# print(lower_text)
# # верхній регістр text.upper()
# lower_text = text.upper()
# print(lower_text)

# # заміна символів
# text = 'a big RED fox is eating 23 red apples'
# # замінити слово red на blue
# new_text = text.replace('red', 'blue')
# print(new_text)
# #зміна регістра
# new_text = text.lower().replace('red', 'blue')
# print(new_text)
#
# # видалити слово
# new_text = text.replace('red', '')
# print(new_text)
#
# # Умови з str
# text = 'a big RED fox is eating 23 red apples'
# # чи є щось в рядку?
# print('a' in text) # True or False
# print('apple' in text)
# if 'apple' in text:
#     print('є в тексті')
# else:
#     print('немає в тексті')
#
# # чи є всі симоли у певному регістрі
#
text = 'Hello 123'
if text.islower():
    print('нижній регістр')
else:
    new_text = text.lower()
    print('не нижній регістр')
    print(new_text)
#
# # чи всі символи - літера
# print(text.isalpha())
#
# # чи всі цифри
# print(text.isdigit())