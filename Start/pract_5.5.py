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

max_word = max(word_length)
min_word = min(word_length)
max_word_inx = word_length.index(max_word)
min_word_inx = word_length.index(min_word)
print(f'Найдовше слово:  {teхt_list[max_word_inx]}')
print(f'Найкоротше слово:  {teхt_list[min_word_inx]}')

