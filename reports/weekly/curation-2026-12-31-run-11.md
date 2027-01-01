# Curation report: 2026-12-31 run 11

Base master beddc32e534d3f7f301dccba1a563a3f515fd7d1 ('Update official AI policy register', 2026-12-31 18:49 CST): 1,831 items, 343 sources.
Input: /workspace/research/research-pass-2026-12-31-run-11.json, 5 candidates (0 updates, 5 new).
Result: 4 new records APPROVED, 0 updates, 1 NEEDS_REVIEW, 0 REJECTED. Items 1,831 → 1,835; sources 343 → 347.
Base data.json sha256 3356adb6728e16cd8d367875915581ef3a327146366f6e85ac5078b7cf50d1aa; prepared data.json sha256 f2cb7b025b56a1f923ec443c2406d7ea13920ad453256000b772f60bf9c0db6b.
Pull request PR_NUMBER_PLACEHOLDER on branch weekly-curation/2026-12-31-run-11 against master beddc32e534d3f7f301dccba1a563a3f515fd7d1 is open, awaiting Keashyn's review, and not merged.

Each new record carries one history entry dated 2026-12-31 ('Added after verification against the official source (...)'), and the researcher's history for new records is not carried over. No candidate field was silently corrected. No US-FR-, CYBERLAW- or CYBERSTANDARD- record was added, changed or removed (1,444 protected records are unchanged). No 1 Jan 2027 status transitions were applied; all statuses are accurate as of 2026-12-31.


## Records added

- **India · IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026**: [Consultation Paper on Regulatory Framework for Artificial Intelligence in India: Towards a Safe, Trusted, Innovative, Inclusive and Future-Ready AI Ecosystem](https://innovateindia.mygov.in/ai-consultation/). Consultation; publicationDate 2026-12-24; effectiveDate —.
- **Australia · Australian Capital Territory · AU-ACT-CYBER-SECURITY-POLICY-2026**: [ACT Government Cyber Security Policy](https://www.act.gov.au/open/act-government-cyber-security-policy). Adopted policy; publicationDate 2026-12-16; effectiveDate —.
- **Australia · Tasmania · AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025**: [Tasmania’s Protective Security Policy Framework (TAS-PSPF)](https://www.dpac.tas.gov.au/_security/resources/framework/Tasmanias-Protective-Security-Policy-Framework-TAS-PSPF-Version-2.1-December-2025.PDF). Adopted policy; publicationDate 2025-12; effectiveDate —.
- **Australia · South Australia · AU-SA-CYBER-SECURITY-FRAMEWORK-2025**: [South Australian Cyber Security Framework (V2.0)](https://www.security.sa.gov.au/__data/assets/pdf_file/0008/1164545/SA-Cyber-Security-Framework-V2.0.pdf). Adopted policy; publicationDate 2025-06-23; effectiveDate —.

## Records materially changed

None. This run had no update candidates.

## Checked without change

No candidate was checked and left unchanged as a no-op. Held items listed by the researcher were not re-proposed and were not changed.


## Held for review (NEEDS_REVIEW)

- **Australia · Victoria · AU-VIC-PROTECTIVE-DATA-SECURITY-STANDARDS-2019** (new; https://ovic.vic.gov.au/information-security/standards/): The proposed status 'Adopted policy' and instrumentType 'Statutory standards' are a judgment call, and master has no precedent for standards issued under the Privacy and Data Protection Act 2014. A status that is a judgment call is NEEDS_REVIEW. Not added, and its source was not added. Question for Keashyn: How should standards issued under the Privacy and Data Protection Act 2014 be labeled (status and instrumentType)?

## Rejected

None.

## Orchestrator focus points

1. **Victorian Protective Data Security Standards:** OVIC states VPDSS V2.0 was issued on 28 October 2019 under sections 86 and 87 of the Privacy and Data Protection Act 2014 (Vic), and describes 12 high-level mandatory requirements. The proposed status 'Adopted policy' and instrumentType 'Statutory standards' are not law labels, but the choice is a judgment call with no master precedent. The January 2026 OVIC PDF is implementation guidance V2.4 for standards V2.0, not a newer standards version. **NEEDS_REVIEW**. Question for Keashyn: How should standards issued under the Privacy and Data Protection Act 2014 be labeled (status and instrumentType)?
2. **Tasmanian Protective Security Policy Framework:** Version 2.1, December 2025. The framework is broader than cyber security, but section 9 contains core information-security requirements, including security of technology and information assets and application of the Tasmanian Government Cyber Security Policy principles. That content is substantial, so the record is in scope. **APPROVED**.
3. **ACT and SA cyber frameworks:** ACT policy PDF is Version 3.6, updated 16 December 2026, with mandatory requirements subject to waiver. SA framework PDF is V2.0, Cabinet approved June 2025, Compliance Mandatory; Ruling 6 dates Cabinet approval to 23 June 2025 and calls V2.0 the most recent version. **APPROVED**.
4. **Jurisdiction labels:** Australia · Victoria, Australia · Tasmania, Australia · Australian Capital Territory and Australia · South Australia are already on master.
5. **Deduplication:** No candidate matched master by id, normalized sourceUrl or normalized title. Near-matches are different documents, including run-10 records AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024, AU-TAS-RESPONSIBLE-AI-POLICY-2026, AU-ACT-AI-POLICY-2025, AU-NSW-CYBER-SECURITY-POLICY-2026, AU-SA-RESPONSIBLE-AI-POLICY-2026 and AU-SA-AI-ETHICS-POLICY-2026. No GROK- record is one of these documents.
6. **India consultation:** The MyGov page says the website belongs to MyGov, Ministry of Electronics & Information Technology, Government of India, and that MeitY invites comments from 24 December 2026 to 31 January 2027. meity.gov.in did not yield a readable notice, so no alternate sourceUrl is suggested. **APPROVED**.

## Jurisdictions or feeds that could not be checked

- **dpac.tas.gov.au and act.gov.au (direct curl):** HTTP 403 Cloudflare challenge. The official TAS-PSPF PDF, ACT policy page and ACT policy PDF opened via webFetch.
- **meity.gov.in:** pages returned client-rendered shells without notice text; webFetch of https://www.meity.gov.in/dpdp-ai-consultation returned HTTP 403. The consultation was verified on the MyGov page and the linked MeitY consultation paper PDF.
- **Federal Register / US-FR ingest:** not scanned (maintained by workflow scripts).

## Coverage limits

This run verified only the 5 researcher candidates; it is not a full sweep of all jurisdictions. Absence of a record is not evidence that no instrument exists.

## Decisions

### AU-VIC-PROTECTIVE-DATA-SECURITY-STANDARDS-2019: NEEDS_REVIEW (new)
Official URL: https://ovic.vic.gov.au/information-security/standards/

HELD as NEEDS_REVIEW: the proposed status 'Adopted policy' and instrumentType 'Statutory standards' are a judgment call, and master has no precedent for standards issued under an Act. The VPDSS are mandatory standards issued under sections 86 and 87 of the Privacy and Data Protection Act 2014 (Vic). Under the verification rule, a status that is a judgment call is NEEDS_REVIEW. The record and its source are not added. Question for Keashyn: how should standards issued under the Privacy and Data Protection Act 2014 be labeled (status and instrumentType)? Source verification: Opened ovic.vic.gov.au standards page. Title is Victorian Protective Data Security Standards V2.0. The page says the Commissioner issued V2.0 on 28 October 2019 under sections 86 and 87 of the Privacy and Data Protection Act 2014 (Vic), replacing the July 2016 standards, and that the standards were tabled in Parliament and published in the Gazette. The standards page calls them 12 high level mandatory requirements. The framework page says adherence is mandatory for organisations in scope of Parts 4 and 5 of the Act. No newer standards version was found: the January 2026 PDF is Implementation Guidance Version 2.4 for Standards Version 2.0. Status Adopted policy and instrumentType Statutory standards are not law statuses or law types. Summary does not call the standards legislation. Jurisdiction Australia · Victoria is already on master. No duplicate by id, normalized sourceUrl or normalized title, including GROK- records and the run-10 Victorian guideline.

Suggested next step: Ask Keashyn to choose the status and instrumentType for standards issued under the Privacy and Data Protection Act 2014. The candidate proposes 'Adopted policy' and 'Statutory standards'; neither was changed.

Quoted source text — title: Victorian Protective Data Security Standards V2.0 | mandatory: The Victorian Protective Data Security Standards (VPDSS) establish 12 high level mandatory requirements to protect public sector information | dates: on 28 October 2019, Sven Bluemmel, Victorian Information Commissioner, revoked the Victorian Protective Data Security Standards issued in July 2016 and issued the Victorian Protective Data Security Standards V2.0 in accordance with sections 86 and 87 of the Privacy and Data Protection Act 2014 (Vic). The Standards have been tabled in Parliament and published in the Gazette, bringing them into full effect. | framework: Adherence to the Standards is mandatory for all organisations within the scope of Parts 4 and 5 of the Privacy and Data Protection Act 2014 | guidance_version: Victorian Protective Data Security Standards Version 2.0; Implementation Guidance Version 2.4; Publication date January 2026

Near-matches (not duplicates): AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024 (Run-10 Victoria record, different document (generative AI administrative guideline).)

Evidence: evidence/vic.txt, evidence/vic_fw.txt, evidence/vic_pdf.txt


### AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025: APPROVED (new)
Official URL: https://www.dpac.tas.gov.au/_security/resources/framework/Tasmanias-Protective-Security-Policy-Framework-TAS-PSPF-Version-2.1-December-2025.PDF

Direct curl of the DPAC PDF returned a Cloudflare 403. The official PDF opened via webFetch. Title Tasmania’s Protective Security Policy Framework. Document release table shows Version 2.1, December 2025, Annual Review. No newer version is listed. Accountable Authorities must apply the framework in accordance with an agency risk assessment conducted to ISO 31000:2018, and submit an annual self-assessment. The document says the TAS-PSPF is not explicitly legislated. Scope: it is broader than cyber, but section 9 sets core information-security requirements (INFOSEC-1 to INFOSEC-3), including that the Accountable Authority must ensure the security of technology and information assets, and INFOSEC-3 requires application of the Tasmanian Government Cyber Security Policy cybersecurity principles. That information-security content is substantial, so the record is in scope. Summary says it is an administrative framework, not legislation, and notes the separate cyber policy. Jurisdiction Australia · Tasmania is already on master. Not a duplicate of AU-TAS-RESPONSIBLE-AI-POLICY-2026 or the Commonwealth PSPF directions.

Quoted source text — title: Tasmania’s Protective Security Policy Framework | version: This document is Version 2.1 of Tasmania’s Protective Security Policy Framework. ... 2.1 December 2025 L Grover Annual Review | authority: Accountable Authorities must apply the TAS-PSPF in accordance with their agency risk assessment. The risk assessment must be conducted and maintained in accordance with ISO 31000:2018 | not_legislated: The TAS-PSPF is not explicitly legislated, though it is underpinned and supported by existing legislation and Australian and International Standards. | infosec: Core requirement 9 The Accountable Authority must ensure the security of technology and information assets to safeguard data, information and privacy ... ensure application of the Tasmanian Government Cyber Security Policy cybersecurity principles

Near-matches (not duplicates): AU-TAS-RESPONSIBLE-AI-POLICY-2026 (Run-10 Tasmania record on dpac.tas.gov.au, different document (responsible AI policy).); CYBERLAW-AU-PSPF-DIRECTION-KASPERSKY-2025 (Australian Government PSPF direction, different instrument.); CYBERLAW-AU-PSPF-DIRECTION-DEEPSEEK-2025 (Australian Government PSPF direction, different instrument.); CYBERLAW-AU-PSPF-DIRECTION-TIKTOK-2023 (Australian Government PSPF direction, different instrument.)

Evidence: evidence/tas_wf.md


### AU-ACT-CYBER-SECURITY-POLICY-2026: APPROVED (new)
Official URL: https://www.act.gov.au/open/act-government-cyber-security-policy

Direct curl of act.gov.au returned a Cloudflare 403. The transparency portal page and the linked policy PDF opened via webFetch. Page title ACT Government Cyber Security Policy, managed by Chief Minister, Treasury and Economic Development Directorate, last updated 18 December 2026. PDF: Version 3.6, Updated 16 December 2026, approved by the ACT Government Chief Information Security Officer. No newer version is shown. The policy sets a baseline of mandatory cyber security standards and practices; MUST means an absolute requirement, and a waiver must be approved. Summary says it is administrative government policy, not legislation. Jurisdiction Australia · Australian Capital Territory is already on master. Not a duplicate of AU-ACT-AI-POLICY-2025 or AU-NSW-CYBER-SECURITY-POLICY-2026.

Quoted source text — page: ACT Government Cyber Security Policy. This page is managed by: Chief Minister, Treasury and Economic Development Directorate Last updated: 18 December 2026 | pdf: ACT Government Cyber Security Policy Version: 3.6 Updated: 16 December 2026 Approved by: ACT Government Chief Information Security Officer | mandatory: set a baseline of mandatory cyber security standards and practices for ICT systems. MUST, or the terms REQUIRED or SHALL, mean that the policy is an absolute requirement of the ACT Government. A policy waiver must be approved to proceed without complying.

Near-matches (not duplicates): AU-ACT-AI-POLICY-2025 (Run-10 ACT record, different document (AI policy).); AU-NSW-CYBER-SECURITY-POLICY-2026 (Run-10 NSW cyber security policy, different jurisdiction and document.)

Evidence: evidence/act_wf.md, evidence/act_pdf_wf.md


### AU-SA-CYBER-SECURITY-FRAMEWORK-2025: APPROVED (new)
Official URL: https://www.security.sa.gov.au/__data/assets/pdf_file/0008/1164545/SA-Cyber-Security-Framework-V2.0.pdf

Opened the official PDF on security.sa.gov.au. It is the South Australian Cyber Security Framework, document control Version V2.0, Approved by Cabinet, Approved date June 2025, Original date of approval November 2019, Compliance Mandatory. Ruling 6 on security.sa.gov.au says SACSF V2.0 was approved by Cabinet on 23 June 2025 and gives the 23 March 2026 implementation deadline. Ruling 6 calls V2.0 the most recent version. Summary describes a Cabinet-approved mandatory framework and says it is not legislation. publicationDate 2025-06-23 is the Cabinet approval date stated in Ruling 6; the PDF itself gives June 2025. Jurisdiction Australia · South Australia is already on master. Not a duplicate of the run-10 SA AI policies.

Quoted source text — title: South Australian Cyber Security Framework | control: Approved by Cabinet | Version V2.0 | Approved date June 2025 | Original date of approval November 2019 | Compliance Mandatory | ruling: the most recent version, SACSF V2.0, approved by Cabinet on 23 June 2025. ... government agencies must have completed the following activities by 23 March 2026

Near-matches (not duplicates): AU-SA-RESPONSIBLE-AI-POLICY-2026 (Run-10 South Australia record, different document (Responsible AI Policy).); AU-SA-AI-ETHICS-POLICY-2026 (Run-10 South Australia record, different document (AI Ethics Policy).); CYBERSTANDARD-SAMA-CYBER-SECURITY-FRAMEWORK-2017 (Title similarity only; Saudi SAMA framework, different document.)

Evidence: evidence/sa.txt, evidence/sa_r6.txt


### IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026: APPROVED (new)
Official URL: https://innovateindia.mygov.in/ai-consultation/

Opened innovateindia.mygov.in/ai-consultation/. The page footer says: This website belongs to MyGov, Ministry of Electronics & Information Technology, Government of India. The page says the Ministry of Electronics and Information Technology invites comments on the Consultation Paper, and comments may be sent to ai.regulation@meity.gov.in. Dates shown: SUBMISSION OPEN 24/12/2026 - 31/01/2027; Timeline 24th December 2026 Start Date and 31st January 2027 End Date. The linked PDF is headed Government of India, Ministry of Electronics and Information Technology (MeitY), Consultation Paper, draft for stakeholder consultation, 24th December 2026. Title matches. Status Consultation is correct while comments are open through 31 January 2027. Summary says it is a consultation and not binding law. meity.gov.in pages returned JavaScript shells with no readable notice text, and webFetch of meity.gov.in/dpdp-ai-consultation got 403, so no MeitY-site notice was confirmed and no alternate sourceUrl is suggested. No duplicate.

Quoted source text — official: This website belongs to MyGov, Ministry of Electronics & Information Technology, Government of India. | issuer: The Ministry of Electronics and Information Technology invites comments on the Consultation Paper | dates: SUBMISSION OPEN 24/12/2026 - 31/01/2027 | 24th December 2026 Start Date | 31st January 2027 End Date | pdf: GOVERNMENT OF INDIA MINISTRY OF ELECTRONICS AND INFORMATION TECHNOLOGY (MeitY) CONSULTATION PAPER Regulatory Framework for Artificial Intelligence in India ... Draft for Stakeholder Consultation 24th December 2026

Near-matches: none.

Evidence: evidence/in.txt, evidence/in.html, evidence/in_pdf.txt, evidence/meity_ai.html


## Validation

```
base parses True; prepared data parses True
base hash unchanged True
base sha256 3356adb6728e16cd8d367875915581ef3a327146366f6e85ac5078b7cf50d1aa
prepared data sha256 f2cb7b025b56a1f923ec443c2406d7ea13920ad453256000b772f60bf9c0db6b
base roundtrip indent=2 ensure_ascii=False trailing newline True
prepared data roundtrip indent=2 ensure_ascii=False trailing newline True
patch roundtrip indent=2 ensure_ascii=False trailing newline True
duplicate ids in prepared data 0
no duplicate ids True
statuses not allowed []
all statuses allowed True
new ids ['IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026', 'AU-ACT-CYBER-SECURITY-POLICY-2026', 'AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025', 'AU-SA-CYBER-SECURITY-FRAMEWORK-2025']
new ids == approved True
removing added ids leaves master id sequence True
every master record identical True
no records removed True
protected records (1444) unchanged True; protected count after 1444
protected records preserved True
no reserved id added True
item count 1831 -> 1835 rise 4 approved 4
item count rose only by approved True
sources 343 -> 347
sources rose only by approved new sources True
existing sources prefix kept True
added sources match approved records and were new True
added source urls absent from base sources True
held VIC record absent from prepared data and patch True
held VIC source absent from prepared data and patch True
rejected or held new records absent True
lastChecked same True
cybersecurityCatalog same True
top-level keys unchanged True
NEW AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 | sourceUrl True
NEW AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 | status Adopted policy allowed | type Government policy framework | history 1 added-entry | jurisdiction exists | topic form | candidate fields unchanged True
placement AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 pred AU-ACT-CYBER-SECURITY-POLICY-2026 pred>= and succ AU-SA-CYBER-SECURITY-FRAMEWORK-2025 succ< True
patch matches prepared data and predecessor AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 True
dedupe AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 no id, normalized url or normalized title duplicate True
NEW AU-ACT-CYBER-SECURITY-POLICY-2026 | sourceUrl True
NEW AU-ACT-CYBER-SECURITY-POLICY-2026 | status Adopted policy allowed | type Government policy | history 1 added-entry | jurisdiction exists | topic form | candidate fields unchanged True
placement AU-ACT-CYBER-SECURITY-POLICY-2026 pred AU-SA-AI-ETHICS-POLICY-2026 pred>= and succ AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 succ< True
patch matches prepared data and predecessor AU-ACT-CYBER-SECURITY-POLICY-2026 True
dedupe AU-ACT-CYBER-SECURITY-POLICY-2026 no id, normalized url or normalized title duplicate True
NEW AU-SA-CYBER-SECURITY-FRAMEWORK-2025 | sourceUrl True
NEW AU-SA-CYBER-SECURITY-FRAMEWORK-2025 | status Adopted policy allowed | type Government policy framework | history 1 added-entry | jurisdiction exists | topic form | candidate fields unchanged True
placement AU-SA-CYBER-SECURITY-FRAMEWORK-2025 pred AU-TAS-PROTECTIVE-SECURITY-FRAMEWORK-2025 pred>= and succ CYBERLAW-FR-LOI-2026-1234-RESILIENCE-CYBERSECURITE succ< True
patch matches prepared data and predecessor AU-SA-CYBER-SECURITY-FRAMEWORK-2025 True
dedupe AU-SA-CYBER-SECURITY-FRAMEWORK-2025 no id, normalized url or normalized title duplicate True
NEW IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026 | sourceUrl True
NEW IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026 | status Consultation allowed | type Consultation paper | history 1 added-entry | jurisdiction exists | topic form | candidate fields unchanged True
placement IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026 pred SG-CSA-SPF-AGENTIC-OFFENSIVE-ADVISORY-2026 pred>= and succ FR-RESILIENCE-CYBERSECURITY-BILL-2024 succ< True
patch matches prepared data and predecessor IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026 True
dedupe IN-MEITY-AI-REGULATORY-FRAMEWORK-CONSULTATION-2026 no id, normalized url or normalized title duplicate True
patch sources match True
diff deleted lines 0
diff has no deletions True
diff does not add held VIC record or source True
ALL VALIDATION CHECKS PASSED
```
