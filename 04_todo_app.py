"""
Простой ToDo List на Python (без базы данных)
Запущен: вабкодинг для GitHub портфолио
Услуга на Fiverr/Upwork: "ToDo приложение за 1 день - $40"
"""

import os
import json

# Загрузка списка задач из файла tasks.json
file_path = "tasks.json"

def load_tasks():
    """Загрузить задачи из файла"""
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return []

def save_tasks(tasks):
    """Сохранить задачи в файл"""
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

def main():
    tasks = load_tasks()

    print("=== ToDo List ===")
    print(f"Задач: {len(tasks)}\n")

    while True:
        print("Команды: show | add | delete | quit")
        command = input("> ").strip().lower()

        if command == 'show':
            print("Ваш список:")
            for i, task in enumerate(tasks, 1):
                status = "✅" if task['done'] else "⚪"
                print(f"{status} {i}. {task['text']}")
            print()

        elif command == 'add':
            text = input("Новая задача: ").strip()
            if text:
                tasks.append({'text': text, 'done': False})
                save_tasks(tasks)
                print(f"✅ Добавлена задача {len(tasks)}\n")

        elif command == 'delete':
            n = int(input("Номер задачи для удаления (или q): ")) or 0
            if n != 0 and 1 <= n <= len(tasks):
                del tasks[n-1]
                save_tasks(tasks)
                print(f"Удалена задача {len(tasks)}\n")

        elif command == 'quit':
            save_tasks(tasks)
            print("Пока! 👋")
            break

if __name__ == "__main__":
    main()
