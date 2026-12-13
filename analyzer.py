import json

def load_requests(filename):
    with open(filename, "r", encoding="utf-8") as file:
        loaded_requests = json.load(file)
    return loaded_requests


def count_by_status(loaded_requests):
    count_new = 0
    count_inwork = 0
    count_ready = 0
    not_status = 0
    status_x = 0
    unknow_status = 0
    status_none = 0
    for request in loaded_requests:
        if "status" not in request:
            not_status +=1
            continue
        elif request["status"] is None:
            status_none +=1
            continue
        elif request["status"] == "":
            status_x += 1
            continue
        if request["status"] == "новая":
            count_new += 1
        elif request["status"] == "готово":
            count_ready += 1
        elif request["status"] == "в работе":
            count_inwork +=1
        else:
            unknow_status += 1
    return {"новая": count_new, "в работе": count_inwork, "готово": count_ready, "без статуса": not_status, "пустой статус": status_x, "неизвестный статус": unknow_status, "статус null": status_none}


if __name__ == "__main__":
    try:
        loaded_requests = load_requests("lesson_21_requests.json")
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
    


  
    
    
