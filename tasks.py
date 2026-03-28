def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст\n")
        return
    print("Список задач: ")
    for task_id, task in tasks.items():
        status = "[x]" if task["done"] else "[ ]"
        print(f"{task_id}. {task['title']} {status}")
    print()

def add_task(tasks):
    title=input("Введите текст задачи: ").strip()
    if not title:
        print("Задача не может быть пустой\n")
        return
    new_id = max(tasks.keys(), default=0) + 1
    tasks[new_id] = {"title": title, "done": False}
    print("Задача добавлена\n")
    
def complete_task(tasks):
    show_tasks(tasks)
    try:
        task_id = int(input("Введите номер задачи: "))
        if task_id in tasks:
            tasks[task_id]["done"] = True
            print("Задача отмечена как выполненая\n")
        else:
            print("Нет такой задачи\n")
    except ValueError:
        print("Ошибка: ведите число\n")

def change_task(tasks):
    if not tasks:
        print("Список задач пуст\n")
        return
    show_tasks(tasks)
    try:
        task_id = int(input("Введите номер задачи: "))
        if task_id in tasks:
            new_title=input("Введите изменения: ").strip()
            if new_title:
                tasks[task_id]["title"] = new_title
                print("Задача изменена\n")
        else:
            print("Нет такой задачи\n")
    except ValueError:
        print("Ошибка: ведите число\n")

def delete_task(tasks):
    if not tasks:
        print("Список задач пуст\n")
        return
    show_tasks(tasks)
    try:
        task_id = int(input("Введите номер задачи: "))
        if task_id in tasks:
            c=input("Вы уверены? (да/нет): ").lower()
            if c == "да":
                del tasks[task_id]
                print("Задача удалена\n")
            else:
                print("Удаление отменено\n")
        else:
            print("Нет такой задачи\n")
    except ValueError:
        print("Ошибка: ведите число\n")
   
tasks={}
while True:
    command=int(input("""Список команд:
    1. Показать задачи
    2. Добавить задачу
    3. Отметить задачу выполненной
    4. Изменить задачу
    5. Удалить задачу
    6. Выход\n
Выберите команду: """))
    match command:
        case 1:
            show_tasks(tasks)
        case 2:
            add_task(tasks)
        case 3:
            complete_task(tasks)
        case 4:
            change_task(tasks)
        case 5:
            delete_task(tasks)
        case 6:
            print("Выход из программы")
            break
        case _:
            print("Нет такой команды")