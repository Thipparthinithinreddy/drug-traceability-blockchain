import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from traceability import DrugTraceabilityLedger  # noqa: E402


class TestDrugTraceabilityLedger(unittest.TestCase):
    def setUp(self):
        self.ledger = DrugTraceabilityLedger()
        self.ledger.add_drug("Crocin", 30, 100, "Used for cold and body pain.")

    def test_add_drug_starts_in_production_state(self):
        rows = self.ledger.view_tracing()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["current_tracing_info"], "Production State")

    def test_update_tracing_appends_history(self):
        self.ledger.update_tracing("Crocin", "Logistics: in shipment process")
        drug = self.ledger.drugs["Crocin"]
        self.assertEqual(len(drug.history), 2)
        self.assertEqual(drug.current_status, "Logistics: in shipment process")

    def test_duplicate_drug_rejected(self):
        with self.assertRaises(ValueError):
            self.ledger.add_drug("Crocin", 30, 10, "duplicate")

    def test_unknown_drug_update_rejected(self):
        with self.assertRaises(KeyError):
            self.ledger.update_tracing("Nope", "Shipped")

    def test_chain_verifies_and_detects_tampering(self):
        self.ledger.update_tracing("Crocin", "Delivered to pharmacy")
        self.assertTrue(self.ledger.verify_chain())
        self.ledger.chain[1].payload["price"] = 999999
        self.assertFalse(self.ledger.verify_chain())


if __name__ == "__main__":
    unittest.main()
