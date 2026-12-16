def add_task_to_file(file_path):
    new_task = "Tee väike paus."
    with open(file_path, "a", encoding="utf-8") as file:
        file.write("\n" + new_task + "\n")


add_task_to_file("todo.txt")
