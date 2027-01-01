# Curation report: 2026-12-31 run 12

Base master 4341faa3cd6abb536781acf1ae683cbf9dd08419 ('Merge pull request #44 from Keashyn/cursor/regulatory-risk-matrix-2c8a', 2026-12-31 19:12 CST): 1,835 items, 347 sources.
Input: /workspace/research/research-pass-2026-12-31-run-12.json, 2 candidates (0 updates, 2 new).
Result: 1 new record APPROVED, 0 updates, 1 NEEDS_REVIEW, 0 REJECTED. Items 1,835 → 1,836; sources 347 → 348.
Base data.json sha256 d18930cd56fb404d51738dcfcf6f12e9fa743750db0f558d88e5ec1b91075762; prepared data.json sha256 ccef4d979f1df0e182164f2828e449496b0995df4065768dcb998f99d6c96b58.
Pull request PR_NUMBER_PLACEHOLDER on branch weekly-curation/2026-12-31-run-12 against master 4341faa3cd6abb536781acf1ae683cbf9dd08419 is open, awaiting Keashyn's review, and not merged.

Each new record carries one history entry dated 2026-12-31 ('Added after verification against the official source (...)'), and the researcher's history for new records is not carried over. No candidate field was silently corrected. No US-FR-, CYBERLAW- or CYBERSTANDARD- record was added, changed or removed (1,444 protected records are unchanged). No 1 Jan 2027 status transitions were applied; all statuses are accurate as of 2026-12-31 in CT.


## Records added

- **Denmark · DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026**: [Bekendtgørelse om udpegning af markedsovervågningsmyndigheder for visse af de forbudte former for AI-praksis og gennemsigtighedsforpligtelserne i henhold til AI-loven](https://www.retsinformation.dk/eli/lta/2026/1577). Enacted; publicationDate 2026-12-30; effectiveDate 2027-01-01.

## Records materially changed

None. This run had no update candidates.

## Checked without change

No candidate was checked and left unchanged as a no-op. Held items listed by the researcher were not re-proposed and were not changed.


## Held for review (NEEDS_REVIEW)

- **Denmark · DK-LOV-1514-AI-ACT-2026** (new; https://www.retsinformation.dk/eli/lta/2026/1514): Opened the official Retsinformation page and XML. The title matches. LOV nr 1514 af 29/12/2026 was adopted by Folketinget; Retsinformation lists Forsknings-, Uddannelses- og Digitaliseringsministeriet as Ressort. It was published in Lovtidende A on 30/12/2026, and § 19 says it enters into force the day after publication in Lovtidende, which is 31 December 2026. The candidate's status In force is therefore correct as of 31 December 2026. HELD as NEEDS_REVIEW because the candidate records effectiveDate '—', whereas this run calls for In force with effectiveDate 2026-12-31 when publication on 2026-12-30 is shown and master precedent is consistent. I did not change the candidate. Master has related precedents for recording calendar dates computed from relative commencement, but no exact 'day after publication' precedent, and it is not uniform. The summary accurately reflects the law, including the repeal. Jurisdiction Denmark and topic form are correct. No master record covers the same 2026 instrument. Suggested fix, not applied: effectiveDate 2026-12-31, keeping status In force. Question for Keashyn: Should DK-LOV-1514-AI-ACT-2026 be added as In force with effectiveDate 2026-12-31, the day after its official publication on 30 December 2026, or with effectiveDate '—' as submitted because § 19 gives only a relative commencement rule?

## Rejected

None.

## Orchestrator focus points

1. **DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026:** "BEK nr 1577 af 29/12/2026"; Ressort "Forsknings-, Uddannelses- og Digitaliseringsministeriet"; "Offentliggørelsesdato: 30/12/2026"; "§ 3. Bekendtgørelsen træder i kraft den 1. januar 2027." Enacted, effectiveDate 2027-01-01. **APPROVED**.
2. **DK-LOV-1514-AI-ACT-2026:** "LOV nr 1514 af 29/12/2026"; "Offentliggørelsesdato: 30/12/2026"; "§ 19. Loven træder i kraft dagen efter bekendtgørelsen i Lovtidende." In force from 31 December 2026. The candidate's effectiveDate is '—'. **NEEDS_REVIEW**.
3. **Day-after-publication precedent:** No master record was found whose text expressly states that it enters into force the day after publication. The closest related records store a calendar effective date for relative commencement: KZ-AI-2025-230 (In force; published 2025-11-17; effectiveDate 2026-01-18; entered into force 60 calendar days after first official publication), EU-2024-1689 (In force; published 2024-07-12; effectiveDate 2024-08-01; entered into force 20 days later), EU-AI-ACT-SANDBOXES-IMPLEMENTING-REGULATION-2026-2487 (In force; effectiveDate 2026-12-01, taken from EUR-Lex metadata), and US-PA-SB806-AI-DECEPTIVE-ADVERTISING-2026 (In force; curator-decided effectiveDate 2026-12-21, 60 days after approval). GROK-BE7780DB080BE0D8, EU-CYBER-SANCTIONS-NONAME05716-LISTING-2026 and EU-DECISION-2026-2274 enter into force on the date of publication and record that date. Other relative-commencement records have no effective date: PE-DS-115-2025-PCM and KG-DIGITAL-CODE-178-2025 (null), and CA-C22-LAWFUL-ACCESS-2026 ('—', with commencement also partly dependent on an order in council). VN-AI-DECREE-142-2026 is effective the day after its publication date (2026-04-30 to 2026-05-01), but master only says it took effect per the official gazette.
4. **Repeal:** Lov nr. 1514, § 19, stk. 2, states: "Stk. 2. Lov nr. 467 af 14. maj 2025 om supplerende bestemmelser til forordningen om kunstig intelligens ophæves." This repeals the law recorded in protected record CYBERLAW-DK-LOV-467-2025-KUNSTIG-INTELLIGENS, which master still lists as In force. That protected record was not changed; the catalog maintainers may need to review it.
5. **Jurisdiction and deduplication:** Both candidates use 'Denmark', matching master, and topics of the form "Area · subtopic". Neither candidate matches master by id, normalized sourceUrl or normalized title, including officialTitle, GROK- and CYBERLAW- records. Near-matches to the 2026 law are different instruments: CYBERLAW-DK-LOV-467-2025-KUNSTIG-INTELLIGENS (the repealed 2025 law) and EU-AIA-2024-1689-DENMARK (the EU AI Act).

## Jurisdictions or feeds that could not be checked

- **retsinformation.dk (direct curl):** the HTML was a JavaScript shell. Both official pages opened via webFetch, and both official XML versions opened directly.
- **Federal Register / US-FR ingest:** not scanned (maintained by workflow scripts).

## Coverage limits

This run verified only the 2 researcher candidates; it is not a full sweep of all jurisdictions. Absence of a record is not evidence that no instrument exists.

## Decisions

### DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026: APPROVED (new)
Official URL: https://www.retsinformation.dk/eli/lta/2026/1577

Opened the official Retsinformation page and XML. The title matches exactly. BEK nr 1577 af 29/12/2026 was issued by Forsknings-, Uddannelses- og Digitaliseringsministeriet and published in Lovtidende A on 30/12/2026. It enters into force on 1 January 2027. As of 31 December 2026 in CT, status Enacted with effectiveDate 2027-01-01 is correct. Jurisdiction Denmark matches master, and the topic has the required form. The summary matches §§ 1–3 and states that the commencement date has not arrived. No duplicate by id, sourceUrl or normalized title, including GROK- and CYBERLAW- records.

Quoted source text — instrument: BEK nr 1577 af 29/12/2026 | ministry: Ressort: Forsknings-, Uddannelses- og Digitaliseringsministeriet; Administrerende myndighed: Digitaliseringsstyrelsen | publication: Offentliggørelsesdato: 30/12/2026; Offentliggjort i (publiceringsmedie): Lovtidende A | commencement: § 3. Bekendtgørelsen træder i kraft den 1. januar 2027.

Near-matches: none.

Evidence: evidence/bek_wf.md, evidence/lov-1577-alt.xml


### DK-LOV-1514-AI-ACT-2026: NEEDS_REVIEW (new)
Official URL: https://www.retsinformation.dk/eli/lta/2026/1514

Opened the official Retsinformation page and XML. The title matches. LOV nr 1514 af 29/12/2026 was adopted by Folketinget; Retsinformation lists Forsknings-, Uddannelses- og Digitaliseringsministeriet as Ressort. It was published in Lovtidende A on 30/12/2026, and § 19 says it enters into force the day after publication in Lovtidende, which is 31 December 2026. The candidate's status In force is therefore correct as of 31 December 2026. HELD as NEEDS_REVIEW because the candidate records effectiveDate '—', whereas this run calls for In force with effectiveDate 2026-12-31 when publication on 2026-12-30 is shown and master precedent is consistent. I did not change the candidate. Master has related precedents for recording calendar dates computed from relative commencement, but no exact 'day after publication' precedent, and it is not uniform. The summary accurately reflects the law, including the repeal. Jurisdiction Denmark and topic form are correct. No master record covers the same 2026 instrument.

Quoted source text — instrument: LOV nr 1514 af 29/12/2026 | ministry: Ressort: Forsknings-, Uddannelses- og Digitaliseringsministeriet | publication: Offentliggørelsesdato: 30/12/2026; Offentliggjort i (publiceringsmedie): Lovtidende A | commencement: § 19. Loven træder i kraft dagen efter bekendtgørelsen i Lovtidende. | repeal: Stk. 2. Lov nr. 467 af 14. maj 2025 om supplerende bestemmelser til forordningen om kunstig intelligens ophæves.

Near-matches (not duplicates): CYBERLAW-DK-LOV-467-2025-KUNSTIG-INTELLIGENS (Protected record of the earlier 2025 law, which § 19, stk. 2, of the 2026 law repeals. It is a different instrument, not a duplicate of the 2026 law. Left unchanged.); EU-AIA-2024-1689-DENMARK (EU AI Act applicability record for Denmark, a different instrument.)

Evidence: evidence/lov_wf.md, evidence/lov-1514-alt.xml


## Validation

```
base parses True; prepared data parses True
base hash unchanged True
base sha256 d18930cd56fb404d51738dcfcf6f12e9fa743750db0f558d88e5ec1b91075762
prepared data sha256 ccef4d979f1df0e182164f2828e449496b0995df4065768dcb998f99d6c96b58
base roundtrip indent=2 ensure_ascii=False trailing newline True
prepared data roundtrip indent=2 ensure_ascii=False trailing newline True
patch roundtrip indent=2 ensure_ascii=False trailing newline True
duplicate ids in prepared data 0
no duplicate ids True
statuses not allowed []
all statuses allowed True
new ids ['DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026']
new ids == approved True
removing added ids leaves master id sequence True
every master record identical True
no records removed True
protected records (1444) unchanged True; protected count after 1444
protected records preserved True
CYBERLAW-DK-LOV-467-2025-KUNSTIG-INTELLIGENS unchanged True
no reserved id added True
item count 1835 -> 1836 rise 1 approved 1
item count rose only by approved True
sources 347 -> 348
existing sources prefix kept True
added sources are new approved source urls True
held LOV record and source absent from prepared data and patch True
lastChecked same True
cybersecurityCatalog same True
top-level keys unchanged True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 sourceUrl present True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 status Enacted allowed, future effective date means Enacted True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 one history entry dated 2026-12-31 True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 candidate fields unchanged True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 jurisdiction Denmark exists on master and topic form True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 natural descending slot, pred None, succ US-FR-2026-26468 True
DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 patch matches prepared data and predecessor True
dedupe DK-BEK-1577-AI-MARKET-SURVEILLANCE-2026 no match in master by id, normalized url or normalized title/officialTitle True
dedupe DK-LOV-1514-AI-ACT-2026 no match in master by id, normalized url or normalized title/officialTitle True
patch sources match and no updates True
diff deleted lines 0
diff has no deletions True
ALL VALIDATION CHECKS PASSED
```
