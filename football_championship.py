# Програма для обліку та аналізу результатів першості з футболу (Варіант 1)
# Учасники команди: Куценко Володимир (тімлід), Каріна (учасниця)
#
# Виконані завдання:
# 1. [Володимир] Базова програма Завдання 1 (Варіант 1: облік і рейтинг футбольних команд).
# 2. [Каріна] show_statistics(teams) — статистика турнірної таблиці.
# 3. [Каріна] filter_by_points(teams) — фільтрація команд за діапазоном балів.
# 4. [Каріна] update_points(teams) — оновлення балів наявної команди.
# 5. [Володимир] Виправлено delete_record() (регістр, порожній словник), сортування за українським алфавітом і відповідь у solve_variant_1().

UKR_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
UKR_ORDER = {ch: idx for idx, ch in enumerate(UKR_ALPHABET)}


def ukr_sort_key(name):
    """Ключ сортування назв команд за українським алфавітом."""
    return [UKR_ORDER.get(ch, 100 + ord(ch)) for ch in name.lower()]


def sort_by_points_desc(teams):
    """Сортує словник у порядку спадання кількості балів (зайнятих місць)."""
    sorted_items = sorted(teams.items(), key=lambda item: item[1], reverse=True)
    teams.clear()
    teams.update(sorted_items)


def display_all(teams):
    """Виведення на екран усіх значень словника."""
    if not teams:
        print("Словник порожній.")
        return
    print("\n--- Усі команди першості з футболу ---")
    for position, (team, points) in enumerate(teams.items(), start=1):
        print(f"{position:>2}. Команда: {team:<15} | Бали: {points:>3}")


def add_record(teams):
    """Додавання нового запису до словника з обробкою винятків."""
    team = input("\nВведіть назву футбольної команди: ").strip()
    if not team:
        print("Помилка: Назва команди не може бути порожньою.")
        return
    if any(existing.lower() == team.lower() for existing in teams):
        print(f"Помилка: Команда '{team}' уже є у словнику.")
        return
    try:
        points = int(input("Введіть кількість набраних балів: "))
        if points < 0:
            print("Помилка: Кількість балів не може бути від'ємною.")
            return
        if points in teams.values():
            print(
                f"Помилка: Кількість балів ({points}) уже належить іншій команді "
                "(усі значення мають бути різними)."
            )
            return
        teams[team] = points
        sort_by_points_desc(teams)
        print(f"Команду '{team}' (балів: {points}) успішно додано!")
    except ValueError:
        print("Помилка: Кількість балів має бути цілим числом. Запис не додано.")


def delete_record(teams):
    """Видалення запису зі словника (без урахування регістру) з обробкою KeyError."""
    if not teams:
        print("Словник порожній.")
        return
    team = input("\nВведіть назву команди для видалення: ").strip()
    if not team:
        print("Помилка: Назва команди не може бути порожньою.")
        return
    found_team = next((name for name in teams if name.lower() == team.lower()), None)
    try:
        if found_team is None:
            raise KeyError(team)
        del teams[found_team]
        print(f"Команду '{found_team}' успішно видалено!")
    except KeyError:
        print(f"Помилка: Команду з назвою '{team}' не знайдено у словнику.")


def display_sorted(teams):
    """Перегляд вмісту словника за відсортованими ключами (український алфавіт)."""
    if not teams:
        print("Словник порожній.")
        return
    print("\n--- Команди (відсортовані за назвою) ---")
    for team in sorted(teams.keys(), key=ukr_sort_key):
        print(f"Команда: {team:<15} | Бали: {teams[team]:>3}")


def solve_variant_1(teams):
    """
    Визначає:
    а) місце додаткової (10-ї) команди, яка не стала чемпіоном і не посіла останнє місце;
    б) назви команд, які набрали менше балів, ніж ця команда.
    """
    print("\n--- Завдання Варіанта 1 ---")
    if len(teams) < 2:
        print("Помилка: У словнику має бути щонайменше 2 команди.")
        return
    new_team = input("Введіть назву додаткової (10-ї) команди: ").strip()
    if not new_team:
        print("Помилка: Назва команди не може бути порожньою.")
        return
    if any(existing.lower() == new_team.lower() for existing in teams):
        print(f"Помилка: Команда '{new_team}' уже є у словнику.")
        return
    try:
        new_points = int(input("Введіть кількість балів цієї команди: "))
    except ValueError:
        print("Помилка: Кількість балів має бути цілим числом.")
        return
    if new_points < 0:
        print("Помилка: Кількість балів не може бути від'ємною.")
        return
    if new_points in teams.values():
        print(
            f"Помилка: Кількість балів ({new_points}) уже належить іншій команді. "
            "За умовою жодна пара команд не має однакових балів."
        )
        return
    sorted_teams = sorted(teams.items(), key=lambda item: item[1], reverse=True)
    max_points = sorted_teams[0][1]
    min_points = sorted_teams[-1][1]
    if new_points > max_points:
        print(
            f"Помилка: За умовою команда не стала чемпіоном "
            f"(бали мають бути меншими за {max_points})."
        )
        return
    if new_points < min_points:
        print(
            f"Помилка: За умовою команда не зайняла останнє місце "
            f"(бали мають бути більшими за {min_points})."
        )
        return
    # а) Місце команди = кількість команд із більшою кількістю балів + 1
    teams_above = sum(1 for _, points in sorted_teams if points > new_points)
    place = teams_above + 1
    # б) Назви команд, які набрали менше балів
    lower_teams = [team for team, points in sorted_teams if points < new_points]
    print("-" * 40)
    print(f"а) Команда '{new_team}' (балів: {new_points}) зайняла {place} місце.")
    print("б) Команди, які набрали менше балів:")
    for team in lower_teams:
        print(f"- {team} (балів: {teams[team]})")
    print("-" * 40)
    save_choice = input(f"Додати команду '{new_team}' до словника? (так/ні): ").strip().lower()
    if save_choice == "так":
        teams[new_team] = new_points
        sort_by_points_desc(teams)
        print(f"Команду '{new_team}' успішно внесено до турнірної таблиці.")
    elif save_choice == "ні":
        print(f"Команду '{new_team}' не додано до словника.")
    else:
        print("Некоректна відповідь (очікувалось 'так' або 'ні'). Команду не додано.")


def show_statistics(teams):
    """Виводить загальну статистику турнірної таблиці."""
    if not teams:
        print("Словник порожній.")
        return
    sorted_teams = sorted(teams.items(), key=lambda item: item[1], reverse=True)
    total_points = sum(teams.values())
    avg_points = total_points / len(teams)
    leader_name, leader_points = sorted_teams[0]
    last_name, last_points = sorted_teams[-1]

    print("\n--- Статистика турнірної таблиці ---")
    print(f"Кількість команд: {len(teams)}")
    print(f"Загальна сума балів: {total_points}")
    print(f"Середній бал команд: {avg_points:.2f}")
    print(f"Лідер (чемпіон): {leader_name} ({leader_points} балів)")
    print(f"Останнє місце: {last_name} ({last_points} балів)")
    print(f"Різниця між лідером і останнім місцем: {leader_points - last_points} балів")
    if len(sorted_teams) >= 2:
        second_name, second_points = sorted_teams[1]
        print(f"Відрив від 2-го місця ({second_name}): {leader_points - second_points} балів")


def filter_by_points(teams):
    """Виводить команди, кількість балів яких входить у заданий діапазон."""
    if not teams:
        print("Словник порожній.")
        return
    print("\n--- Фільтрація команд за кількістю балів ---")
    try:
        min_points = int(input("Введіть мінімальну кількість балів: "))
        max_points = int(input("Введіть максимальну кількість балів: "))
    except ValueError:
        print("Помилка: Межі діапазону мають бути цілими числами.")
        return
    if min_points < 0 or max_points < 0:
        print("Помилка: Кількість балів не може бути від'ємною.")
        return
    if min_points > max_points:
        print("Помилка: Мінімальне значення не може бути більшим за максимальне.")
        return

    matched = [
        (team, points)
        for team, points in sorted(teams.items(), key=lambda item: item[1], reverse=True)
        if min_points <= points <= max_points
    ]
    if not matched:
        print(f"Немає команд із балами в діапазоні [{min_points}; {max_points}].")
        return
    print(f"Команди з балами від {min_points} до {max_points}:")
    for position, (team, points) in enumerate(matched, start=1):
        print(f"{position:>2}. Команда: {team:<15} | Бали: {points:>3}")


def update_points(teams):
    """Оновлює кількість балів наявної команди (без урахування регістру)."""
    if not teams:
        print("Словник порожній.")
        return
    print("\n--- Оновлення балів команди ---")
    team_input = input("Введіть назву команди для оновлення балів: ").strip()
    if not team_input:
        print("Помилка: Назва команди не може бути порожньою.")
        return
    found_team = next((name for name in teams if name.lower() == team_input.lower()), None)
    if found_team is None:
        print(f"Помилка: Команду '{team_input}' не знайдено у словнику.")
        return
    try:
        new_points = int(input(f"Введіть нову кількість балів для '{found_team}': "))
    except ValueError:
        print("Помилка: Кількість балів має бути цілим числом.")
        return
    if new_points < 0:
        print("Помилка: Кількість балів не може бути від'ємною.")
        return
    if new_points == teams[found_team]:
        print(f"Помилка: Команда '{found_team}' уже має {new_points} балів (значення не змінилося).")
        return
    if new_points in teams.values():
        print(
            f"Помилка: Кількість балів ({new_points}) уже належить іншій команді "
            "(усі значення мають бути різними)."
        )
        return
    old_points = teams[found_team]
    teams[found_team] = new_points
    sort_by_points_desc(teams)
    print(f"Бали команди '{found_team}' оновлено: {old_points} -> {new_points}.")


def main():
    # Початковий словник: n = 9 команд у порядку спадання набраних балів (унікальні значення)
    teams_dict = {
        "Динамо": 68,
        "Шахтар": 65,
        "Кривбас": 57,
        "Полісся": 50,
        "Рух": 49,
        "Дніпро-1": 46,
        "Ворскла": 35,
        "Колос": 32,
        "Олександрія": 30,
    }
    while True:
        print("\n" + "=" * 45)
        print("                 ГОЛОВНЕ МЕНЮ")
        print("=" * 45)
        print("1. Вивести всі записи")
        print("2. Додати новий запис")
        print("3. Видалити запис")
        print("4. Переглянути словник (відсортований за ключами)")
        print("5. Виконати завдання (Варіант 1)")
        print("6. Показати статистику турнірної таблиці")
        print("7. Фільтрувати команди за діапазоном балів")
        print("8. Оновити кількість балів команди")
        print("0. Вийти з програми")
        print("=" * 45)
        choice = input("Оберіть дію (0-8): ").strip()
        if choice == "1":
            display_all(teams_dict)
        elif choice == "2":
            add_record(teams_dict)
        elif choice == "3":
            delete_record(teams_dict)
        elif choice == "4":
            display_sorted(teams_dict)
        elif choice == "5":
            solve_variant_1(teams_dict)
        elif choice == "6":
            show_statistics(teams_dict)
        elif choice == "7":
            filter_by_points(teams_dict)
        elif choice == "8":
            update_points(teams_dict)
        elif choice == "0":
            print("Робота програми завершена.")
            break
        else:
            print("Помилка: Невірний вибір! Будь ласка, введіть число від 0 до 8.")


if __name__ == "__main__":
    main()
