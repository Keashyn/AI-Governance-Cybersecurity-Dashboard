#!/usr/bin/env python3
"""Fetch public Federal Register AI-related documents and maintain a deduplicated history.

This tracker is informational, not legal advice. Final rules stay "Enacted"
until their Federal Register effective_on date, then become "In force" on a
later run. The comparison uses an injectable UTC calendar date so the mapping
can be tested without depending on the local clock.
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data.json"
API = "https://www.federalregister.gov/api/v1/documents.json?" + urllib.parse.urlencode({
    "conditions[term]": '"artificial intelligence" OR AI',
    "per_page": 100,
    "order": "newest",
    "fields[]": ["title", "document_number", "type", "publication_date", "effective_on", "agencies", "html_url", "abstract"]
}, doseq=True)
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def fetch():
    req = urllib.request.Request(API, headers={"User-Agent": "AIGovernanceWatch/1.0 (public official-source tracker)"})
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r).get("results", [])


def norm(s):
    return re.sub(r"\s+", " ", (s or "")).strip()


def utc_today(today=None):
    """Return YYYY-MM-DD in UTC. `today` may be a date, datetime, or ISO date string."""
    if today is None:
        return datetime.now(timezone.utc).date().isoformat()
    if isinstance(today, datetime):
        if today.tzinfo is None:
            today = today.replace(tzinfo=timezone.utc)
        return today.astimezone(timezone.utc).date().isoformat()
    if isinstance(today, date):
        return today.isoformat()
    text = str(today).strip()
    if not ISO_DATE.fullmatch(text):
        raise ValueError(f"today must be an ISO date, got {today!r}")
    return text


def parse_iso_date(value):
    text = str(value or "").strip()
    return text if ISO_DATE.fullmatch(text) else ""


def document_status(doc, today):
    """Map a Federal Register document to an existing register status.

    Proposed rules stay Proposed. Notices stay Guidance. A final Rule whose
    effective_on date is after the UTC calendar day is Enacted (formally
    adopted, not yet in force). On the effective date and afterwards it is
    In force. A Rule with no parseable effective_on keeps the previous
    In force mapping. Other types stay Consultation.
    """
    kind = (doc.get("type") or "Notice").lower()
    if "proposed" in kind:
        return "Proposed"
    if "notice" in kind:
        return "Guidance"
    if "rule" in kind:
        effective = parse_iso_date(doc.get("effective_on"))
        if effective and effective > utc_today(today):
            return "Enacted"
        return "In force"
    return "Consultation"


def item_from_document(doc, today):
    ident = "US-FR-" + doc["document_number"]
    agency = ", ".join(a.get("name", "") for a in doc.get("agencies", [])) or "Federal agency"
    return {
        "id": ident,
        "jurisdiction": "United States · Federal",
        "regulator": agency,
        "title": norm(doc.get("title")),
        "instrumentType": doc.get("type", "Federal Register document"),
        "status": document_status(doc, today),
        "publicationDate": doc.get("publication_date"),
        "effectiveDate": doc.get("effective_on") or "—",
        "topic": "AI · federal rulemaking",
        "sourceUrl": doc.get("html_url"),
        "summary": norm(doc.get("abstract"))[:700],
        "history": [],
    }


def apply_documents(data, documents, today):
    """Update data in memory. Does not write data.json."""
    now = utc_today(today)
    byid = {x["id"]: x for x in data["items"]}
    added = updated = 0
    for doc in documents:
        item = item_from_document(doc, now)
        ident = item["id"]
        old = byid.get(ident)
        if old is None:
            item["history"] = [{"date": now, "change": "Added from the Federal Register’s public API."}]
            byid[ident] = item
            added += 1
            continue
        changed = []
        for k in ("title", "status", "effectiveDate", "summary", "sourceUrl"):
            if old.get(k) != item.get(k) and item.get(k):
                changed.append(k)
        if changed:
            history = list(old.get("history") or [])
            old.update(item)
            history.append({"date": now, "change": "Material source update: " + ", ".join(changed) + "."})
            old["history"] = history
            updated += 1
    data["items"] = sorted(byid.values(), key=lambda x: (x.get("publicationDate") or "", x["id"]), reverse=True)
    data["lastChecked"] = now
    return {"added": added, "updated": updated, "items": data["items"]}


def main(argv=None, data_path=None, documents=None, today=None):
    args = list(sys.argv[1:] if argv is None else argv)
    dry_run = False
    for arg in args:
        if arg == "--dry-run":
            dry_run = True
        else:
            raise SystemExit(f"Unknown argument: {arg}")
    path = Path(data_path) if data_path else DATA
    data = json.loads(path.read_text())
    now = utc_today(today)
    docs = fetch() if documents is None else documents
    apply_documents(data, docs, now)
    if dry_run:
        print(f"DRY RUN — data.json is not written; {len(data['items'])} total records")
        return 0
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"Checked Federal Register; {len(data['items'])} total records")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
