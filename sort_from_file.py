def sort_data_alph(file_path):
    tasks = []
    with open(file_path, encoding="utf-8") as file:
        for line in file:
            task = line.strip()
            if task:
                tasks.append(task)

    tasks.sort()

    with open(file_path, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


sort_data_alph("todo.txt")
