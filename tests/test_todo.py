import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pytest
from todo import get_conn, add_task, list_tasks, complete_task, remove_task


@pytest.fixture
def conn(tmp_path):
    db_file = tmp_path / "test.db"
    connection = get_conn(db_file)
    yield connection
    connection.close()


def test_add_task(conn):
    tid = add_task(conn, "Write docs")
    assert tid == 1
    rows = list_tasks(conn)
    assert rows == [(1, "Write docs", 0)]


def test_complete_task(conn):
    tid = add_task(conn, "Ship feature")
    assert complete_task(conn, tid) is True
    rows = list_tasks(conn)
    assert rows[0][2] == 1


def test_complete_nonexistent_task(conn):
    assert complete_task(conn, 999) is False


def test_remove_task(conn):
    tid = add_task(conn, "Delete me")
    assert remove_task(conn, tid) is True
    assert list_tasks(conn) == []


def test_remove_nonexistent_task(conn):
    assert remove_task(conn, 999) is False


def test_list_multiple_tasks_ordered(conn):
    add_task(conn, "First")
    add_task(conn, "Second")
    rows = list_tasks(conn)
    assert [r[1] for r in rows] == ["First", "Second"]
