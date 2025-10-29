def load_tasks():
    try:
        with open("tasks.txt") as f:
            return [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        f.write("\n".join(tasks))

tasks = load_tasks()

while True:
    print("\nTasks:", tasks)
    cmd = input("add/view/done/exit: ").lower()
    if cmd == "add":
        task = input("Enter task: ")
        tasks.append(task)
        save_tasks(tasks)
    elif cmd == "view":
        for i, t in enumerate(tasks, 1): print(f"{i}. {t}")
    elif cmd == "done":
        i = int(input("Task no: ")) - 1
        if 0 <= i < len(tasks):
            tasks.pop(i)
            save_tasks(tasks)
    elif cmd == "exit":
        break
