
import memory


def test_save_and_get_memories(tmp_path, monkeypatch):
    test_db = tmp_path / "test_memory.db"

    monkeypatch.setattr(memory, "DATABASE_NAME", str(test_db))

    memory.initialize_memory()

    memory.save_memory("favourite_language", "Python")
    memory.save_memory("career_goal", "AI Engineer")

    memories = memory.get_memories()

    assert ("favourite_language", "Python") in memories
    assert ("career_goal", "AI Engineer") in memories


def test_update_existing_memory(tmp_path, monkeypatch):
    test_db = tmp_path / "test_memory.db"

    monkeypatch.setattr(memory, "DATABASE_NAME", str(test_db))

    memory.initialize_memory()

    memory.save_memory("favourite_language", "Python")
    memory.save_memory("favourite_language", "Java")

    assert memory.search_memory("favourite_language") == "Java"


def test_search_missing_memory(tmp_path, monkeypatch):
    test_db = tmp_path / "test_memory.db"

    monkeypatch.setattr(memory, "DATABASE_NAME", str(test_db))

    memory.initialize_memory()

    assert memory.search_memory("unknown") is None
