#!/usr/bin/env python3
"""Offline checks for Federal Register status and effective-date mapping."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import ingest

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data.json"
DATA_DIGEST = hashlib.sha256(DATA_PATH.read_bytes()).hexdigest()
TODAY = "2026-12-31"


def rule(**kwargs):
    doc = {
        "title": "Example final rule",
        "document_number": "2026-00001",
        "type": "Rule",
        "publication_date": "2026-12-01",
        "effective_on": "2026-12-15",
        "agencies": [{"name": "Example Agency"}],
        "html_url": "https://www.federalregister.gov/documents/2026/12/01/2026-00001/example",
        "abstract": "Example abstract.",
    }
    doc.update(kwargs)
    return doc


class StatusMappingTests(unittest.TestCase):
    def test_future_effective_date_is_enacted(self):
        doc = rule(effective_on="2027-03-01")
        self.assertEqual(ingest.document_status(doc, TODAY), "Enacted")
        item = ingest.item_from_document(doc, TODAY)
        self.assertEqual(item["status"], "Enacted")
        self.assertEqual(item["effectiveDate"], "2027-03-01")

    def test_past_effective_date_is_in_force(self):
        doc = rule(effective_on="2026-12-15")
        self.assertEqual(ingest.document_status(doc, TODAY), "In force")
        self.assertEqual(ingest.item_from_document(doc, TODAY)["status"], "In force")

    def test_today_effective_date_is_in_force(self):
        doc = rule(effective_on=TODAY)
        self.assertEqual(ingest.document_status(doc, TODAY), "In force")
        self.assertEqual(ingest.item_from_document(doc, TODAY)["effectiveDate"], TODAY)

    def test_injected_today_controls_the_comparison(self):
        doc = rule(effective_on="2027-01-01")
        self.assertEqual(ingest.document_status(doc, "2026-12-31"), "Enacted")
        self.assertEqual(ingest.document_status(doc, "2027-01-01"), "In force")
        self.assertEqual(ingest.document_status(doc, "2027-01-02"), "In force")

    def test_rule_without_effective_date_stays_in_force(self):
        doc = rule(effective_on=None)
        self.assertEqual(ingest.document_status(doc, TODAY), "In force")
        self.assertEqual(ingest.item_from_document(doc, TODAY)["effectiveDate"], "—")

    def test_proposed_rule_and_notice_are_unchanged(self):
        proposed = rule(type="Proposed Rule", effective_on="2027-03-01")
        notice = rule(type="Notice", document_number="2026-00002", effective_on=None)
        self.assertEqual(ingest.document_status(proposed, TODAY), "Proposed")
        self.assertEqual(ingest.document_status(notice, TODAY), "Guidance")


class LaterRunTests(unittest.TestCase):
    def test_enacted_rule_flips_to_in_force_after_the_date_passes(self):
        doc = rule(document_number="2026-26468", effective_on="2027-03-01")
        data = {"items": [], "lastChecked": "2026-12-30"}
        ingest.apply_documents(data, [doc], "2026-12-31")
        stored = data["items"][0]
        self.assertEqual(stored["id"], "US-FR-2026-26468")
        self.assertEqual(stored["status"], "Enacted")
        self.assertEqual(stored["effectiveDate"], "2027-03-01")
        first_history = list(stored["history"])

        ingest.apply_documents(data, [doc], "2027-03-01")
        stored = next(item for item in data["items"] if item["id"] == "US-FR-2026-26468")
        self.assertEqual(stored["status"], "In force")
        self.assertEqual(stored["effectiveDate"], "2027-03-01")
        self.assertEqual(stored["history"][: len(first_history)], first_history)
        self.assertIn("status", stored["history"][-1]["change"])

    def test_existing_future_rule_is_corrected_without_dropping_history(self):
        data = {
            "items": [{
                "id": "US-FR-2026-22174",
                "jurisdiction": "United States · Federal",
                "regulator": "Example Agency",
                "title": "Example final rule",
                "instrumentType": "Rule",
                "status": "In force",
                "publicationDate": "2026-10-30",
                "effectiveDate": "2027-07-01",
                "topic": "AI · federal rulemaking",
                "sourceUrl": "https://www.federalregister.gov/documents/2026/12/01/2026-00001/example",
                "summary": "Example abstract.",
                "history": [{"date": "2026-11-08", "change": "Added from the Federal Register’s public API."}],
            }]
        }
        doc = rule(document_number="2026-22174", publication_date="2026-10-30", effective_on="2027-07-01")
        ingest.apply_documents(data, [doc], TODAY)
        stored = data["items"][0]
        self.assertEqual(stored["status"], "Enacted")
        self.assertEqual(stored["effectiveDate"], "2027-07-01")
        self.assertEqual(stored["history"][0]["date"], "2026-11-08")
        self.assertEqual(len(stored["history"]), 2)


class DryRunTests(unittest.TestCase):
    def test_dry_run_does_not_write_the_register(self):
        original = {"items": [], "lastChecked": "2026-12-30"}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text(json.dumps(original), encoding="utf-8")
            before = path.read_bytes()
            code = ingest.main(["--dry-run"], data_path=path, documents=[rule(effective_on="2027-03-01")], today=TODAY)
            self.assertEqual(code, 0)
            self.assertEqual(path.read_bytes(), before)
        self.assertEqual(hashlib.sha256(DATA_PATH.read_bytes()).hexdigest(), DATA_DIGEST)


if __name__ == "__main__":
    unittest.main()
