from concurrent.futures import ThreadPoolExecutor

import database


def test_connection_can_be_used_and_closed_on_another_thread(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    conn = database.get_connection()

    with ThreadPoolExecutor(max_workers=1) as executor:
        result = executor.submit(
            lambda: conn.execute("SELECT 1").fetchone()[0]
        ).result()
        assert result == 1
        executor.submit(conn.close).result()
