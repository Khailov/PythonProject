import random

# Константи для запитань і дій
TRUTHS = [
    "Яка твоя найбільша мрія?",
    "Чого ти найбільше боїшся?",
    "Який твій найбільший секрет?",
    "Кого ти вважаєш своїм кращим другом?"
]

DARES = [
    "Заспівай будь-яку пісню.",
    "Станцюй 10 секунд.",
    "Зроби 5 присідань.",
    "Скажи комплімент гравцеві праворуч."
]

# --- Функції ---
def get_player_names():
    players = input("Введіть імена гравців через кому: ").split(",")
    clean_players = []
    for p in players:
        name = p.strip()
        if name:
            clean_players.append(name)
    return clean_players

def player_choice(player):
    return input(f"{player}, оберіть 'правда' чи 'дія': ").strip().lower()

def handle_truth(player, results, idx):
    question = random.choice(TRUTHS)
    print(f"{player}, твоє запитання: {question}")
    answer = input("Відповідь: ")
    results[idx].append(f"Правда: {question} -> {answer}")

def handle_dare(player, results, idx):
    task = random.choice(DARES)
    print(f"{player}, твоє завдання: {task}")
    done = input("Виконано? (так/ні): ")
    results[idx].append(f"Дія: {task} -> {done}")

def truth_or_dare():
    players = get_player_names()
    if not players:
        print("Немає гравців!")
        return

    results = [[] for _ in players]  # список списків для результатів
    round_num = 1

    while True:
        print(f"\n=== Раунд {round_num} ===")
        for i, player in enumerate(players):
            choice = player_choice(player)

            if choice == "правда":
                handle_truth(player, results, i)
            elif choice == "дія":
                handle_dare(player, results, i)
            else:
                print("Невірний вибір, пропуск ходу.")
                results[i].append("Невірний вибір")

        # Показати результати
        print("\n--- Результати ---")
        for player, acts in zip(players, results):
            print(f"{player}:")
            for act in acts:
                print("  -", act)

        cont = input("\nПродовжити гру? (так/ні): ").strip().lower()
        if cont != "так":
            print("\nГра завершена!")
            break
        round_num += 1


# --- Запуск ---
truth_or_dare()
