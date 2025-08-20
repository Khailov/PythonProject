# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді після чого показується статистика:
#  скільки літер правильні і стоять в правильному місці
#  скільки літер правильні, але стоять в неправильному місці
# Гра продовжується поки користувач не вгадає слово, або не введе END(в цьому випадку показати
# загадане слово


sycret_word = 'wordy'
word_list = list(sycret_word)


while True:
    user_word = input('Введіть слово: ')
    if len(user_word) > 5:
        print("Введіть слово з п'яти літер")
        continue

    user_list = list(user_word)
    test_correct = 0
    test_wrong = 0

    if user_word == 'END' or word_list == user_list:
        print(f'Загадане слово: {sycret_word}')
        break

    for i in range(len(word_list)):

        if word_list[i] == user_list[i]:
            test_correct += 1
            # if test_correct == 5:
            #     print(f'Ви вгадали слово {sycret_word}')

        elif user_list[i] in word_list:
            test_wrong += 1

    print(f'правильні і стоять в правильному місці: {test_correct}')
    print(f'правильні, але стоять в неправильному місці: {test_wrong}')




