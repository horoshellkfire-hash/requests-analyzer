import json
import argparse
from status_counts import count_by_status
def main():
    parser = argparse.ArgumentParser(description="Анализатор заявок из JSON")
    parser.add_argument(
        "filename",
        nargs="?",
        default="lesson_21_requests.json",
        help="Путь к JSON-файлу с заявками",
    )
    args = parser.parse_args()
    filename = args.filename
    
    try:
        loaded_requests = load_requests(filename)
    except FileNotFoundError:
        print("Файл с заявками не найден")
    except json.JSONDecodeError:
        print("В файле некорректный JSON")
    else:
        if isinstance(loaded_requests, list):
            for request in loaded_requests:
                if not isinstance(request, dict):
                    print("Ошибка: каждая заявка должна быть словарём")
                    break
            else:
                print("Структура JSON корректна")
                stats = count_by_status(loaded_requests)
                total_counted = sum(stats.values())
                print(f"Всего учтено: {total_counted}")
                assert total_counted == len(loaded_requests), "В сводке учтены не все заявки"

                for status, count in stats.items():
                    print(f"{status}: {count}")

                print("Загружено заявок:", len(loaded_requests))
                print("Проверка полной сводки прошла")

                with open("report.json", "w", encoding="utf-8") as file:
                    json.dump(stats, file, ensure_ascii=False, indent=2)

                saved_stats = load_requests("report.json")
                assert saved_stats == stats, "Сохранённый отчёт отличается от сводки"
                print("Отчёт сохранён и проверен")
        else:
            print("Ошибка: в JSON ожидается список заявок")

def load_requests(filename):
    with open(filename, "r", encoding="utf-8") as file:
        loaded_requests = json.load(file)
    return loaded_requests


if __name__ == "__main__":
    main()