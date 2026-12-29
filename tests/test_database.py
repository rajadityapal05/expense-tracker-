import sqlite3
import tempfile
import unittest

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import database


class TestDatabase(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_expenses.db"

        database.DB_PATH = self.db_path
        database.initialize_database()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_database_initializes(self):
        self.assertTrue(self.db_path.exists())

        connection = sqlite3.connect(self.db_path)
        cursor = connection.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name='expenses'"
        )

        result = cursor.fetchone()

        connection.close()

        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()
