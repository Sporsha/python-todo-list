import todo_list
from todo_list import Task, TodoList


def test_create_task():
    task = Task("Learn Python")

    assert task.name == "Learn Python"
    assert task.completed == False

def test_add_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("Study SQL")

    assert len(todo.tasks) == 1
    assert todo.tasks[0].name == "Study SQL"
    assert todo.tasks[0].completed == False    

def test_empty_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("")

    assert len(todo.tasks) == 0

def test_mark_task_completed(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("Learn Python")

    monkeypatch.setattr("builtins.input", lambda _: "1")

    todo.mark_task_completed()

    assert todo.tasks[0].completed == True    


def test_delete_task(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("Learn Python")
    todo.add_task("Study SQL")

    monkeypatch.setattr("builtins.input", lambda _: "1")

    todo.delete_task()

    assert len(todo.tasks) == 1
    assert todo.tasks[0].name == "Study SQL"  

def test_save_tasks(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.txt"
    monkeypatch.setattr(todo_list, "FILE_NAME", file_path)

    todo = TodoList()
    todo.add_task("Learn Python")

    assert file_path.exists()    

def test_load_tasks(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("Learn Python")
    todo.add_task("Study SQL")

    new_todo = TodoList()

    assert len(new_todo.tasks) == 2
    assert new_todo.tasks[0].name == "Learn Python"
    assert new_todo.tasks[1].name == "Study SQL"   

def test_completed_task_persistence(tmp_path, monkeypatch):
    monkeypatch.setattr(todo_list, "FILE_NAME", tmp_path / "tasks.txt")

    todo = TodoList()
    todo.add_task("Learn Python")

    monkeypatch.setattr("builtins.input", lambda _: "1")
    todo.mark_task_completed()

    new_todo = TodoList()

    assert new_todo.tasks[0].completed == True 