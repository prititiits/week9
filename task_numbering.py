from read_from_file import read_from_file


def number_the_tasks(file_path):
    tasks = read_from_file(file_path)

    with open(file_path, "w", encoding="utf-8") as file:
        for number, task in enumerate(tasks, start=1):
            prefix, separator, label = task.partition(". ")
            if separator and prefix.isdecimal():
                task = label
            file.write(f"{number}. {task}\n")


number_the_tasks("todo.txt")
