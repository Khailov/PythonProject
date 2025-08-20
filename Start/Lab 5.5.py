# Є деякий текст. Виведіть по ньому статистику:
            #  кількість слів
            #  середня довжина слова
            #  найдовше слово
            #  найкоротше слово


teхt = 'Є деякий текст. Виведіть по ньому статистику'
teхt_list = teхt.split()
count_word = len(teхt_list)

print(f'Кількість слів в реченні: {count_word}')

word_length = []

for word in teхt_list:
    word_length.append(len(word))
    average = sum(word_length)/len(word_length)
print(f'Середня довжина: {average}')

max_word_inx = word_length.index(max(word_length))
min_word_inx = word_length.index(min(word_length))
print(f'Найдовше слово:  {teхt_list[max_word_inx]}')
print(f'Найкоротше слово:  {teхt_list[min_word_inx]}')

# Є список з іменами. Видаліть лишні пробіли і переведіть
# їх у формат “Прізвище Ім’я”
# Приклад:
# Список: ["іванов пЕТРО", "сидорЕНКО марія", "Коваленко АНДРІЙ", "мИХАЙЛЕНКО оЛЕНА"]
# Практичне завдання
# Результат: ["Іванов Петро", "Сидоренко Марія", "Коваленко Андрій", "Михайленко Олена"]
#
# names = [" іванов пЕТРО",
#  "сидорЕНКО марія ",
#  " Коваленко АНДРІЙ",
#  " мИХАЙЛЕНКО оЛЕНА "]
#
# correct_names = []
#
# for name in names:
#     parts = name.strip().split()
#     last_name = parts[0].capitalize()
#     first_name = parts[1].capitalize()
#     correct_names.append(f"{last_name} {first_name}")
#
# print(correct_names)
