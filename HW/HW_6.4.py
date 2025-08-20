import random

# --- Константи ---
TRUTHS = [
    "Яка твоя найбільша мрія?",
    "Чого ти боїшся найбільше?",
    "Кого з гравців ти вважаєш найсмішнішим?",
    "Яку свою звичку ти хотів би змінити?"
]

DARES = [
    "Заспівай будь-яку пісню.",
    "Зроби 5 присідань.",
    "Скажи комплімент кожному гравцю.",
    "Станцюй протягом 10 секунд."
]

# --- Функції ---

# 1. Отримати імена гравців
def get_players():
    players = input("Введіть імена гравців через кому: ").split(",")
    clean_players = []   # новий список для правильних імен

    for p in players:           # перебираємо всі введені "імена"
        name = p.strip()        # прибираємо пробіли
        if name:                # перевіряємо, що рядок не порожній
            clean_players.append(name)   # додаємо у новий список

    return clean_players

# 2. Вибір дії гравця
def player_choice(player):
    return input(f"{player}, обери (Правда/Дія): ").strip().lower()

# 3. Обробка вибору "Правда"
def handle_truth(player, results):
    question = random.choice(TRUTHS)
    print(f"Запитання для {player}: {question}")
    answer = input("Відповідь: ")
    results[player].append(f"Правда: {question} -> {answer}")

# 4. Обробка вибору "Дія"
def handle_dare(player, results):
    task = random.choice(DARES)
    print(f"Завдання для {player}: {task}")
    input("Натисни Enter після виконання...")
    results[player].append(f"Дія: {task}")

# 5. Основна логіка гри
def truth_or_dare():
    players = get_players()
    if not players:
        print("Немає гравців!")
        return

    results = {player: [] for player in players}
    round_num = 1

    while True:
        print(f"\n=== Раунд {round_num} ===")
        for player in players:
            choice = player_choice(player)

            if choice == "правда":
                handle_truth(player, results)
            elif choice == "дія":
                handle_dare(player, results)
            else:
                print("Невірний вибір, пропуск ходу.")

        # Показати результати
        print("\n--- Результати ---")
        for player, actions in results.items():
            print(f"{player}:")
            for act in actions:
                print("  -", act)

        cont = input("\nПродовжити гру? (так/ні): ").strip().lower()
        if cont != "так":
            print("\nГра завершена!")
            break
        round_num += 1


# --- Запуск гри ---
truth_or_dare()
