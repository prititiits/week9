from read_from_file import read_from_file


def sort_data_alph(file_path):
    tasks = read_from_file(file_path)
    tasks.sort(key=str.lower)

    with open(file_path, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


sort_data_alph("todo.txt")
