def read_from_file(file_path):
    tasks = []
    with open(file_path, encoding="utf-8") as file:
        for line in file:
            task = line.strip()
            if task:
                tasks.append(task)
    return tasks


if __name__ == "__main__":
    for task in read_from_file("todo.txt"):
        print(task)
