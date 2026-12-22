
import productivity


def test_notes(tmp_path, monkeypatch):
    test_db = tmp_path / "test_productivity.db"
    monkeypatch.setattr(productivity, "DATABASE_NAME", str(test_db))

    productivity.initialize_productivity()

    result = productivity.save_note("Learn LangGraph")
    assert result == "Note saved successfully!"

    notes = productivity.get_notes()
    assert "Learn LangGraph" in notes


def test_tasks(tmp_path, monkeypatch):
    test_db = tmp_path / "test_productivity.db"
    monkeypatch.setattr(productivity, "DATABASE_NAME", str(test_db))

    productivity.initialize_productivity()

    result = productivity.add_task("Build AI assistant")
    assert result == "Task added successfully!"

    tasks = productivity.get_tasks()
    assert "Build AI assistant" in tasks
    assert "pending" in tasks

    result = productivity.complete_task(1)
    assert result == "Task marked as completed!"

    tasks = productivity.get_tasks()
    assert "completed" in tasks


def test_invalid_task_id(tmp_path, monkeypatch):
    test_db = tmp_path / "test_productivity.db"
    monkeypatch.setattr(productivity, "DATABASE_NAME", str(test_db))

    productivity.initialize_productivity()

    result = productivity.complete_task(999)
    assert result == "Task ID not found."
