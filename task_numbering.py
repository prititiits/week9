def number_the_tasks(file_path):
    tasks = []
    with open(file_path, encoding="utf-8") as file:
        for line in file:
            task = line.strip()
            if task:
                tasks.append(task)

    numbered = []
    number = 1

    for task in tasks:
        numbered.append(f"{number}. {task}")
        number += 1

    tasks = numbered

    with open(file_path, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


number_the_tasks("todo.txt")
