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