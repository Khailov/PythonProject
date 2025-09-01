        # Завдання 1
        # Створіть клас Message з атрибутами
        #  user – ім’я автора повідомлення
        #  text – текст повідомлення
        #  time – час повідомлення(використайте модуль datetime)
        # приклад datetime.strptime('10:23', '%H:%M')
        # методи:
        #  __str__(self) – повертає текст повідомлення та час
        #  __len__(self) – повертає довжину повідомлення
        #  __gt__(self, other) – перевіряє чи є повідомлення self
        # старішим за other
        # Створіть список з декількома повідомленнями та виведіть
        # його. Відсортуйте список і знову виведіть


import datetime
import time

class Message:
    def __init__(self, user: str, text: str):
        self.user = user
        self.text = text
        self.time = datetime.datetime.now()

    def __str__(self):
        return f'Time: {self.time.strftime('%H:%M:%S')}, user: {self.user}, message: "{self.text}"'

    def __len__(self):
        return len(self.text)

    def __gt__(self, other):
        if isinstance(other, Message):
            return self.time > other.time
        else:
            raise TypeError(f'Нельзя сравнить > типа Message с типом {type(other)}')


mess1 = Message('Vlad', "Hello")
print(mess1)
print(len(mess1))

time.sleep(2)

mess2 = Message('Liza', 'Poka')
print(mess2)

print(mess1 > mess2)

time.sleep(2)

mess3 = Message('Olena', 'Wassup')

messes = [mess3, mess1, mess2]

earliest_mess = min(messes)

print(earliest_mess)

sorted_messes = sorted(messes)

for mess in sorted_messes:
    print(mess)

        # Завдання 2
        # Створіть клас Song з атрибутами
        #  name – назва пісні
        #  author – ім’я автора
        # Практичне завдання
        # методи:
        #  __eq__(self, other) – перевіряє чи дві пісні однакові
        #  __str__(self, other) – повертає рядок з назвою та автором
        # Створіть клас Playlist з атрибутами
        #  songs – список пісень(об’єкти класу Song)
        # методи:
        #  __len__(self) – повертає кількість пісень
        #  __contains__(self, item) – перевіряє чи є пісня в плейлисті
        #  __iter__(self) – повертає літератор для циклу for
        #  add_song(self, song) – додає пісню в плейлист
        #  remove_song(self, song) – видаляє пісню з плейлиста
        # Створіть порожній плейлист
        # Створіть 3 пісні:
        # "Imagine", "John Lennon"
        # "Bohemian Rhapsody", "Queen"
        # "Shape of You", "Ed Sheeran"
        # Добавте їх в плейлист
        # Пройдіться циклом for по плейлисту та виведіть кожну
        # пісню на екран

# Створіть клас Song з атрибутами
#  name – назва пісні
#  author – ім’я автора
# Практичне завдання
# методи:
#  __eq__(self, other) – перевіряє чи дві пісні однакові
#  __str__(self, other) – повертає рядок з назвою та автором
# Створіть клас Playlist з атрибутами
#  songs – список пісень(об’єкти класу Song)
# методи:
#  __len__(self) – повертає кількість пісень
#  __contains__(self, item) – перевіряє чи є пісня в плейлисті
#  __iter__(self) – повертає літератор для циклу for
#  add_song(self, song) – додає пісню в плейлист
#  remove_song(self, song) – видаляє пісню з плейлиста
# Створіть порожній плейлист
# Створіть 3 пісні:
# "Imagine", "John Lennon"
# "Bohemian Rhapsody", "Queen"
# "Shape of You", "Ed Sheeran"
# Добавте їх в плейлист
# Пройдіться циклом for по плейлисту та виведіть кожну
# пісню на екран

class Song:
    def __init__(self, name, author):
        self.name = name
        self.author = author

    def __eq__(self, other):
        return self.name == other.name and self.author == other.author

    def __str__(self):
        return f'{self.name} {self.author}'


class Playlist:
    def __init__(self):
        self.songs = []

    def __len__(self):
        return len(self.songs)

    def __contains__(self, item):
        return item in self.songs

    def __iter__(self):
        return iter(self.songs)

    def add_song(self, song):
        if song not in self.songs:
            self.songs.append(song)

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)


playlist = Playlist()

song1 = Song("Imagine", "John Lennon")
song2 = Song("Bohemian Rhapsody", "Queen")
song3 = Song("Shape of You", "Ed Sheeran")

playlist.add_song(song1)
playlist.add_song(song2)
playlist.add_song(song3)


for song in playlist:
    print(song)

if song1 in playlist:
    print("song1 є в плейлісті")

target_song = Song("Imagine", "John Lennon")

for song in playlist:
    if song == target_song:
        print("ми знайшли те що треба, таргет_сонг є в плейлісті")