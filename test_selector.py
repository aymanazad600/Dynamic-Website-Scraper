"""Offline checks. No Kaggle authentication or network needed."""
import tempfile
import unittest
from pathlib import Path

import agent


class SelectorTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def fixture(self, name, body):
        path = self.folder / name
        path.write_text(body, encoding="utf-8")
        return path

    def test_multiline_customer_record(self):
        p = self.fixture("bank.csv", 'ID,Address\n1,"Main St\nCanada"\n2,Unknown\n')
        self.assertEqual(agent.sample_row_count(p), "2")

    def test_no_false_match_across_files(self):
        a = self.fixture("a.csv", "ID,Price\n1,8\n")
        b = self.fixture("b.csv", "ID,Stock\n1,10\n")
        self.assertEqual(agent.check_fields([a, b], ["Price", "Stock"])["field_check"], "Missing")

    def test_exact_beats_alias(self):
        a = self.fixture("alt.csv", "Exited,CreditScore\n1,500\n")
        b = self.fixture("best.tsv", "Churn Flag\tCredit Score\n1\t500\n")
        need = ["churn flag", "Credit Score"]
        self.assertEqual(agent.check_fields([a], need)["field_check"], "Review")
        self.assertEqual(agent.check_fields([a, b], need)["best_file"], b.name)

    def test_missing_file(self):
        self.assertEqual(agent.check_fields([], ["SKU"])["field_check"], "No readable headers")

    def test_metadata_only(self):
        row = agent.row_from_visible_card(None, {"dataset_ref": "sample/item"}, "bank", True, ["Age"])
        self.assertEqual(row["field_check"], "No readable headers")


if __name__ == "__main__":
    unittest.main()
