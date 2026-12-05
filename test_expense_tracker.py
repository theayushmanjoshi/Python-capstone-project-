"""
Unit tests for the Daily Expense Tracker.
Run with:  python -m unittest test_expense_tracker -v
"""

import os
import tempfile
import unittest
from unittest.mock import patch

import expense_tracker as tracker


class ExpenseTrackerTests(unittest.TestCase):

    def setUp(self):
        # Use a temporary CSV file so the real expenses.csv is never changed.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_file = tracker.DATA_FILE
        tracker.DATA_FILE = os.path.join(self.temp_dir.name, "test_expenses.csv")

    def tearDown(self):
        tracker.DATA_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_new_file_is_created_empty(self):
        self.assertEqual(tracker.load_expenses(), [])
        self.assertTrue(os.path.exists(tracker.DATA_FILE))

    def test_csv_has_correct_header(self):
        tracker.ensure_data_file()
        with open(tracker.DATA_FILE, encoding="utf-8") as file:
            header = file.readline().strip()
        self.assertEqual(header, ",".join(tracker.FIELDNAMES))

    def test_save_then_load_keeps_the_data(self):
        expenses = [
            {
                "id": 1,
                "date": "2026-12-05",
                "category": "Food",
                "description": "Lunch, with friends",
                "amount": 250.0,
            }
        ]
        tracker.save_expenses(expenses)
        loaded = tracker.load_expenses()

        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["description"], "Lunch, with friends")
        self.assertEqual(loaded[0]["amount"], 250.0)
        self.assertEqual(loaded[0]["id"], 1)

    def test_next_id_counts_up_from_the_largest_id(self):
        self.assertEqual(tracker.next_id([]), 1)
        self.assertEqual(tracker.next_id([{"id": 3}, {"id": 7}]), 8)

    def test_file_saved_by_excel_with_bom_can_be_read(self):
        # Excel's "CSV UTF-8" option adds a hidden marker at the start of the file
        with open(tracker.DATA_FILE, "w", encoding="utf-8-sig", newline="") as file:
            file.write("id,date,category,description,amount\n1,2026-12-05,Food,Tea,20.0\n")
        loaded = tracker.load_expenses()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["id"], 1)

    def test_amount_rejects_nan_and_negative_numbers(self):
        with patch("builtins.input", side_effect=["nan", "-5", "30"]):
            self.assertEqual(tracker.ask_amount(), 30.0)


if __name__ == "__main__":
    unittest.main()
