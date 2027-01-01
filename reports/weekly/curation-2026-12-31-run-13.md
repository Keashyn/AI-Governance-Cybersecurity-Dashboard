# Curation report: 2026-12-31 run 13: 1 addition, 1 update, 0 held

Base master c0c4c34b26fb100dcc61be29fd0e1903f141f94d ('Merge pull request #48 from Keashyn/weekly-curation/2026-12-31-run-12b', 2026-12-31 19:34 CST): 1,837 items, 349 sources.
Input: /workspace/research/research-pass-2026-12-31-run-13.json, 2 candidates (1 update, 1 new).
Result: 1 new record APPROVED, 1 update APPROVED, 0 NEEDS_REVIEW, 0 REJECTED. Items 1,837 → 1,838; sources 349 → 350.
Base data.json sha256 6b9009757941480755fdaec4a76dc0706d0e47d85b9970ff22979f59248bf601; prepared data.json sha256 4fd3de7706eaf329f50d38f32871f6a69fa3c8cd2ca5c77a00b10c2d34ef00bf.
Pull request PR_NUMBER_PLACEHOLDER on branch weekly-curation/2026-12-31-run-13 against master c0c4c34b26fb100dcc61be29fd0e1903f141f94d is open, awaiting Keashyn's review, and not merged.

The new record carries one history entry dated 2026-12-31 ('Added after verification against the official source (...)'), and the researcher's history for new records is not carried over. For the approved update, only the changed fields were modified. No candidate field was silently corrected. No US-FR-, CYBERLAW- or CYBERSTANDARD- record was added, changed or removed (1,444 protected records are unchanged). No 1 Jan 2027 status transitions were applied; all statuses are accurate as of 2026-12-31.

## Records added

- **Australia · Tasmania · AU-TAS-CYBER-SECURITY-POLICY-2022**: [Tasmanian Government Cyber Security Policy](https://www.dpac.tas.gov.au/__data/assets/pdf_file/0030/496632/Tasmanian-Government-Cyber-Security-Policy.pdf). Adopted policy; publicationDate 2022-11; effectiveDate —.

## Records materially changed

- **China · CN-NPCSC-AI-LAW-DRAFT-2026**: [中华人民共和国人工智能法（草案） (Artificial Intelligence Law of the People's Republic of China (Draft))](http://www.npc.gov.cn/npc/c2/c30834/202612/t20261228_459499.html). Proposed; publicationDate 2026-12-28; effectiveDate —. Changed: summary, history. The NPC public consultation from 31 December 2026 to 29 January 2027 was added to the summary; a history entry was appended after the existing history.

## Checked without change

No candidate in this run was checked and left unchanged as a no-op. Held items listed by the researcher were not re-proposed and were not changed.

## Held for review (NEEDS_REVIEW)

None.

## Rejected

None.

## Orchestrator focus points

1. **CN-NPCSC-AI-LAW-DRAFT-2026:** Official portal http://www.npc.gov.cn/flcaw/, under "正在进行征求意见": "人工智能法（草案）征求意见 | 2026-12-31 至 2027-01-29". Status remains Proposed and the existing sourceUrl is retained. Master's record before this update equals the run-10 version. The candidate did not include a separate changed_fields list, as in run 9; comparing it with master shows only summary and history differ.
2. **History order:** Appended at the end (oldest first). agents/PROMPTS.md says: "Append a dated history entry for every material change; do not overwrite prior history." Master has 1,292 records with multiple history entries: 1,281 strictly chronological (oldest to newest, allowing equal adjacent dates), 9 with all dates equal, 0 descending, and 2 mixed (VN-AI-DECREE-142-2026 and CN-AI-ANTHROPOMORPHIC-2026, where a later-appended entry carries an earlier date). Earlier approved updates, such as US-PA-SB806-AI-DECEPTIVE-ADVERTISING-2026 and FR-RESILIENCE-CYBERSECURITY-BILL-2024, also end with the update entry. The Orchestrator's suggestion to prefix was not followed.
3. **AU-TAS-CYBER-SECURITY-POLICY-2022:** "VERSION 1.1", "NOVEMBER 2022". TAS-PSPF v2.1 (December 2025) and its INFOSEC-3 policy refer to it. The policy's stated review date, "No later than January 2025", has passed and is disclosed in the summary; no newer version was found. An administrative government policy, not legislation.
4. **Deduplication:** No duplicate of AU-TAS-CYBER-SECURITY-POLICY-2022 was found on master by id, normalized sourceUrl or normalized title (including officialTitle), across all 1,837 master records. AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 and AU-TAS-RESPONSIBLE-AI-POLICY-2026 are separate documents, and none of the 13 GROK- records matches.
5. **Sources:** Added the Tasmanian policy PDF. The Chinese record's existing source is already listed; its sourceUrl did not change, so the consultation portal was not added separately.

## Questions for Keashyn

- **Placement:** Should AU-TAS-CYBER-SECURITY-POLICY-2022 (2022-11) stay at index 9, before CYBERLAW-FR-LOI-2026-1234-RESILIENCE-CYBERSECURITE, which has an empty publicationDate, or be placed with the other 2022 records? The current position follows the insertion rule used in previous runs.

## Jurisdictions or feeds that could not be checked

- **Federal Register / US-FR ingest:** not scanned (maintained by workflow scripts).
- **Research coverage:** the researcher did not directly query most national legislatures, Australian state legislatures, the EU Legislative Observatory or California leginfo in this delta pass.
- **DPAC:** direct requests to the cybersecurity directory returned a Cloudflare challenge; the page opened through another fetch and showed DPAC's Policies and guidelines page. The official PDFs opened directly.

## Coverage limits

This run verified only the 2 researcher candidates; it is not a full sweep of all jurisdictions. No newer Tasmanian Government Cyber Security Policy was found on the official pages checked or in web searches, but this is not exhaustive. Absence of a record is not evidence that no instrument exists.

## Decisions

### CN-NPCSC-AI-LAW-DRAFT-2026: APPROVED (update)
Official URL: http://www.npc.gov.cn/npc/c2/c30834/202612/t20261228_459499.html

The official NPC draft-law consultation portal lists 人工智能法（草案）征求意见 among consultations currently in progress, from 2026-12-31 to 2027-01-29. The retained source page still describes the first reading of the draft on 28 December 2026. Status remains Proposed, and the summary continues to say the draft is not binding law. Master's record is identical to the run-10 version. Only summary and history differ from master.

Quoted source text — section: 正在进行征求意见 (consultations currently in progress) | columns: 法律草案名称 | 征求意见时间 | 参与人数(人) | 意见条数(条) | row: 人工智能法（草案）征求意见 | 2026-12-31 至 2027-01-29 | data: "flxxmc":"人工智能法（草案）征求意见" ... "ksrq":"2026-12-31 00:00:00", "flxxId":"ff808181a22bcb4901a2c618964b5329", "jsrq":"2027-01-29 23:59:59" | original: 《中华人民共和国人工智能法（草案）》12月28日提请十四届全国人大常委会第二十六次会议初次审议。

Near-matches: none.

Evidence: evidence/cn_flcaw.html, evidence/cn_flca_list.json, evidence/list_service.js


### AU-TAS-CYBER-SECURITY-POLICY-2022: APPROVED (new)
Official URL: https://www.dpac.tas.gov.au/__data/assets/pdf_file/0030/496632/Tasmanian-Government-Cyber-Security-Policy.pdf

Opened the official DPAC PDF: version 1.1, November 2022. DPAC's current policies and guidelines page still lists it, and TAS-PSPF v2.1 (December 2025) refers specifically to V1.1. No newer or superseding version was found. The summary discloses the past review date (no later than January 2025). The policy assigns responsibilities to heads of agencies and CEOs within Tasmanian Government agencies; other organisations may adopt it voluntarily. The summary presents it as an administrative government policy, not legislation, and records it as Adopted policy. Jurisdiction 'Australia · Tasmania' and topic 'Cybersecurity · public sector' follow the required forms. No duplicate was found.

Quoted source text — title_version: Tasmanian Government Cyber Security Policy VERSION 1.1 NOVEMBER 2022 Department of Premier and Cabinet | purpose: The purpose of this policy is to provide a consistent, risk-based approach to protecting Tasmanian Government information, systems and services from cyber security threats. | scope: This Policy currently applies to all Tasmanian Government agencies, as listed in Schedule 1 of the State Service Act 2000. Other organisations may choose to adopt this Policy as good practice. | responsibilities: Each Head of Agency or Chief Executive Officer is responsible for ensuring their agency identifies, measures and manages cyber security risks. | history: 1.1 Nov 2022 updated 1.0 Dec 2018 published | review: REVIEW DATE No later than January 2025. | framework: TAS-PSPF: "This document is Version 2.1 of Tasmania’s Protective Security Policy Framework." Date: December 2025. "See link for access to Tasmanian Government Cyber Security Policy – cybersecurity principles: www.dpac.tas.gov.au/divisions/digital_strategy_and_services/resources/Tasmanian-Government-Cyber-Security-Policy-V1.1.pdf" | infosec3: INFOSEC-3 (December 2025): "ensure application of the Tasmanian Government Cyber Security Policy cyber security principles providing safeguarded maintenance of the confidentiality, integrity and availability of information" | listing: DPAC Policies and guidelines: "Cyber Security Policy ... This policy provides a risk-based framework for the protection of government-held information, systems and services. Tasmanian Government Cyber Security Policy Download PDF (216.5KB)"

Near-matches (not duplicates): AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 (Separate overarching protective security framework that refers to the Cyber Security Policy.); AU-TAS-RESPONSIBLE-AI-POLICY-2026 (Separate Tasmanian AI policy.)

Evidence: evidence/tas.pdf, evidence/tas.txt, evidence/tas_fw.pdf, evidence/tas_info_wf.md, evidence/tas_list_wf.md, evidence/tas_cyber_wf.md


## Validation

```
master c0c4c34b26fb100dcc61be29fd0e1903f141f94d
master data.json sha256 6b9009757941480755fdaec4a76dc0706d0e47d85b9970ff22979f59248bf601
prepared data.json sha256 4fd3de7706eaf329f50d38f32871f6a69fa3c8cd2ca5c77a00b10c2d34ef00bf
base, prepared data and patch parse True
data.json roundtrip indent=2 ensure_ascii=False trailing newline True
prepared data roundtrip indent=2 ensure_ascii=False trailing newline True
approved-patch.json roundtrip indent=2 ensure_ascii=False trailing newline True
no duplicate ids True
all statuses allowed True
added ids == approved new ids True
removing added ids leaves master id sequence True
no records removed True
untouched master records 1836
every untouched master record identical True
protected records master 1444; prepared 1444
protected records identical True
no reserved id added, changed or removed True
update base equals run-10 version True
updated record changes only summary and history ['summary', 'history'] True
updated record remains at its position True
updated record status remains Proposed True
updated record matches approved candidate True
earlier history preserved and one entry appended (1 -> 2) True
items 1837 -> 1838; sources 349 -> 350
item count rose only by approved new records True
existing sources kept and only new urls added True
other top-level data unchanged True
new record at natural descending slot index 9, predecessor AU-SA-AI-ETHICS-POLICY-2026, successor CYBERLAW-FR-LOI-2026-1234-RESILIENCE-CYBERSECURITE True
new record has sourceUrl and matches candidate True
new record has one standard first history entry True
new record dedupe against all master True
jurisdiction and topic forms True
patch matches prepared data, predecessor and update target True
diff removed lines 1
  removed: "summary": "Draft comprehensive artificial intelligence law submitted on 28 December 2026 to the 26th session of the Standing Committee of the 14th National People's Congress fo...
diff removals limited to updated summary and trailing comma for appended history True
ALL VALIDATION CHECKS PASSED
```
