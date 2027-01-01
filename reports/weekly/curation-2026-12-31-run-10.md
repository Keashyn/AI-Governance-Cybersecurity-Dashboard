# Curation report: 2026-12-31 run 10

Base master 81b5176b3cb3330b3107a52582d6b7cbac1310e9 ('Update official AI policy register', 2026-12-31 17:00 CST): 1,808 items, 335 sources.
Input: /workspace/research/research-pass-2026-12-31-run-10.json, 8 candidates (0 updates, 8 new).
Result: 8 new records APPROVED, 0 updates, 0 NEEDS_REVIEW, 0 REJECTED. Items 1,808 → 1,816; sources 335 → 343.
Base data.json sha256 f4670d39583989c387f4aab0d80141dcea050f6a007903c69524501be21fe8a7; data.dryrun.json sha256 976af46068a27237a9fa29a340528fd9feb579c0d030c62930f60edbccaef8ae.

Each new record carries one history entry dated 2026-12-31 ('Added after verification against the official source (...)'), and the researcher's history for new records is not carried over. No candidate field was silently corrected. No US-FR-, CYBERLAW- or CYBERSTANDARD- record was added, changed or removed (1,429 protected records are unchanged). No 1 Jan 2027 status transitions were applied; all statuses are accurate as of 2026-12-31. The run-10 changes are in PR #42 (https://github.com/Keashyn/AI-Governance-Cybersecurity-Dashboard/pull/42) on branch weekly-curation/2026-12-31-run-10 against master 81b5176b. Commit 7713dd39e10e40e6389bc125e540a5cd423063d2 carries the data.json changes. The pull request is open and awaiting Keashyn's review, and it isn't merged.


## Records added

- **China · CN-NPCSC-AI-LAW-DRAFT-2026**: [中华人民共和国人工智能法（草案） (Artificial Intelligence Law of the People's Republic of China (Draft))](http://www.npc.gov.cn/npc/c2/c30834/202612/t20261228_459499.html). Proposed; publicationDate 2026-12-28; effectiveDate —.
- **Australia · South Australia · AU-SA-RESPONSIBLE-AI-POLICY-2026**: [Responsible AI Policy (DTF/P13.1)](https://treasury.sa.gov.au/Our-services/ict-digital-cyber-security/policies-and-guidelines/artificial-intelligence/Responsible-AI-Policy.pdf). Adopted policy; publicationDate 2026-12-24; effectiveDate —.
- **Australia · South Australia · AU-SA-AI-ETHICS-POLICY-2026**: [AI Ethics Policy (DTF/P9.2)](https://treasury.sa.gov.au/__data/assets/pdf_file/0004/1194340/AI_Ethics_Policy.pdf). Adopted policy; publicationDate 2026-12-24; effectiveDate —.
- **Australia · New South Wales · AU-NSW-CYBER-SECURITY-POLICY-2026**: [NSW Cyber Security Policy 2026–2027](https://www.nsw.gov.au/nsw-government/digital-nsw/resource-library/cyber-security-policy). Adopted policy; publicationDate 2026-07-06; effectiveDate —.
- **Australia · Tasmania · AU-TAS-RESPONSIBLE-AI-POLICY-2026**: [Policy for the Responsible Use of Artificial Intelligence in the Tasmanian Government](https://www.dpac.tas.gov.au/government-information/governance-ministerial/policies-and-guidelines). Adopted policy; publicationDate 2026-07; effectiveDate —.
- **Australia · Northern Territory · AU-NT-AI-ASSURANCE-FRAMEWORK-2025**: [Artificial Intelligence Assurance Framework](https://dcdd.nt.gov.au/publications/artificial-intelligence-assurance-framework). Adopted policy; publicationDate 2025-11; effectiveDate —.
- **Australia · Australian Capital Territory · AU-ACT-AI-POLICY-2025**: [ACT Government Artificial Intelligence Policy](https://www.act.gov.au/open/act-government-artificial-intelligence-policy). Adopted policy; publicationDate 2025-05; effectiveDate —.
- **Australia · Victoria · AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024**: [Administrative Guideline for the safe and responsible use of Generative Artificial Intelligence in the Victorian Public Sector](https://www.vic.gov.au/administrative-guideline-safe-responsible-use-gen-ai-vps). Adopted policy; publicationDate 2024-11-27; effectiveDate —.

## Records materially changed

None. This run had no update candidates.

## Checked without change

No candidate was checked and left unchanged as a no-op. Held items from earlier runs were not re-proposed and were not changed: AU-DIGITAL-DUTY-OF-CARE-BILL-2026, US-NY-S6954-2026, CA-TBS-AGENTIC-AI-GUIDE-2026, AU-QLD-FAIRA-FRAMEWORK-2026, US-HR5490-2025, FR-ELYSEE-AI-CHILDREN-CHARTER-2026, US-HR10981-2026, UK-ARTIFICIAL-SUPERINTELLIGENCE-BILL-2026, UK-ONLINE-PLATFORMS-REGULATION-BILL-2026, AU-NSW-DIGITAL-WORK-SYSTEMS-ACT-2026, AU-NT-AI-POLICY and AU-SA-CYBER-SECURITY-FRAMEWORK.


## Held for review (NEEDS_REVIEW)

None.

## Rejected

None.

## Orchestrator focus points

1. **CN-NPCSC-AI-LAW-DRAFT-2026:** npc.gov.cn states that the draft Artificial Intelligence Law was submitted on 28 December 2026 to the 26th session of the Standing Committee of the 14th NPC for first reading (6 chapters, 81 articles). Status Proposed. The summary does not mention a public consultation. The NPC draft-comment portal (http://www.npc.gov.cn/flcaw/) does list a public-comment item for the draft from 2026-12-31 to 2027-01-29. That does not fail the check, which only bars a summary from mentioning a consultation the official site does not show. **APPROVED**.
2. **Australian state and territory records:** Each official page or linked official PDF confirms the title and date. NSW, both SA policies, and TAS Part 2 describe mandatory requirements; the Victorian guideline sets minimum requirements with a comply-or-explain duty under s 36A(3) of the Public Administration Act 2004; the ACT policy uses mandatory directorate duties; the NT framework is an adopted government framework. Summaries say the instruments are administrative policy or not legislation. **APPROVED**.
3. **Jurisdiction labels new to master:** Australia · Victoria, Australia · South Australia, Australia · Tasmania, Australia · Australian Capital Territory, Australia · Northern Territory. Each follows the form 'Australia · <full State or Territory name>' already used by Australia · New South Wales, Australia · Queensland and Australia · Western Australia. Australia · New South Wales was already on master and is not new.
4. **Deduplication:** No candidate matched master by id, normalized sourceUrl (scheme, www, trailing slash, query and case ignored) or normalized title. Near-matches that are different documents: AU-NSW-AI-OPERATIONAL-POLICY-2026 (NSW AI policy, not the NSW cyber policy; its summary mentions the replaced NSW AI Ethics Policy, not the SA policy); AU-WA-AI-POLICY-2026 (WA policy and assurance framework, not the NT framework or the ACT policy). No GROK- record is one of these documents. SA AI Ethics Policy version 2.0 says it updates DTF/P9.1, which is not on master.
5. **Run-9 base-commit time:** Master reports/weekly/curation-2026-12-31-run-9.md names base 6640f909 but gives 16:29 CST. Commit 6640f909 is 2026-12-31T22:48:51Z (16:48 CST / 4:48 PM CT). Commit e13ae0a5 is 2026-12-31T22:29:13Z (16:29 CST / 4:29 PM CT). The corrected copy changes only 16:29 CST to 16:48 CST.

## Jurisdictions or feeds that could not be checked

- **dpac.tas.gov.au and act.gov.au (direct curl):** HTTP 403 Cloudflare challenge. The same official pages, and the Tasmanian Part 2 PDF and ACT policy PDF, opened via webFetch and were used for verification.
- **dcdd.nt.gov.au related policy page:** direct curl HTTP 403; opened via webFetch.
- **Federal Register / US-FR ingest:** not scanned (maintained by workflow scripts).

## Coverage limits

This run verified only the 8 researcher candidates; it is not a full sweep of all jurisdictions. See the input file's not_covered list for jurisdictions and feeds not swept in research. Absence of a record is not evidence that no instrument exists. Researcher-held leads, including the NSW Digital Work Systems Act 2026 partial-commencement question, were not candidates and were not added.

## Decisions

### CN-NPCSC-AI-LAW-DRAFT-2026: APPROVED (new)
Official URL: http://www.npc.gov.cn/npc/c2/c30834/202612/t20261228_459499.html

Opened npc.gov.cn first-reading article. It states the draft 中华人民共和国人工智能法（草案） was submitted on 28 December 2026 to the 26th session of the Standing Committee of the 14th NPC for first reading, with 6 chapters and 81 articles. The NPCSC 26th session page lists that article under 2026-12-28. Status Proposed is correct for a draft. The summary does not mention a public consultation. The NPC draft-comment portal (http://www.npc.gov.cn/flcaw/, list loaded from its public listing) does show 人工智能法（草案）征求意见 from 2026-12-31 to 2027-01-29, but the candidate summary does not mention a consultation, so that check passes. No duplicate by id, normalized sourceUrl or normalized title.

Quoted source text — title: 《中华人民共和国人工智能法（草案）》12月28日提请十四届全国人大常委会第二十六次会议初次审议。 | content: 共6章81条 | session_page: 人工智能法草案提请全国人大常委会会议初次审议 2026-12-28 | consultation_portal: 人工智能法（草案）征求意见 | ksrq 2026-12-31 | jsrq 2027-01-29

Near-matches (not duplicates): CN-AI-ETHICS-REVIEW-GUIDELINE-2026 (China AI instrument, different document (ethics-review trial guideline).); CN-GENAI-2023 (China AI instrument, different document (generative AI interim measures).); CYBERLAW-CN-PERSONAL-INFORMATION-PROTECTION-LAW-2021 (npc.gov.cn source, different instrument.)

Evidence: evidence/cn.txt, evidence/cn.html, evidence/cn_session.html, evidence/cn_flca_list.json


### AU-NSW-CYBER-SECURITY-POLICY-2026: APPROVED (new)
Official URL: https://www.nsw.gov.au/nsw-government/digital-nsw/resource-library/cyber-security-policy

Opened nsw.gov.au publication page and the linked PDF. Page title NSW Cyber Security Policy; current edition listed as NSW Cyber Security Policy 2026-2027; PDF heading NSW Cyber Security Policy 2026–2027, July 2026. Publication Date: 06 July 2026; file last updated 08 July 2026; Author Digital NSW. PDF says the policy outlines mandatory minimum cyber security requirements for NSW Government departments and public service agencies. Summary matches and says it is administrative policy, not legislation. Jurisdiction Australia · New South Wales is already on master. Not a duplicate of AU-NSW-AI-OPERATIONAL-POLICY-2026.

Quoted source text — page: NSW Cyber Security Policy 2026-2027 | Author: Digital NSW | Publication Date: 06 July 2026 | File last updated on: 08 July 2026. | pdf: The NSW Cyber Security Policy outlines the mandatory cyber security requirements that all NSW Government departments and public service agencies must put in place | scope_limit: This policy is not mandatory for state-owned corporations, non-government organisations, local government, and universities.

Near-matches (not duplicates): AU-NSW-AI-OPERATIONAL-POLICY-2026 (Same jurisdiction Australia · New South Wales, different document (AI operational policy, not the cyber security policy).)

Evidence: evidence/nsw.txt, evidence/nsw_pdf.txt


### AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024: APPROVED (new)
Official URL: https://www.vic.gov.au/administrative-guideline-safe-responsible-use-gen-ai-vps

Opened vic.gov.au. Title matches exactly. Page says the guideline was endorsed by the Victorian Secretaries Board on 24 September 2024 and made by the Secretary, Department of Premier and Cabinet, on 27 November 2024; page updated 12 February 2025. publicationDate 2024-11-27 is the making date shown on the page; no separate first-publication date is shown. It sets minimum requirements for in-scope public service bodies and public entities, and s 36A(3) requires written reasons if a body operates inconsistently with it. Status Adopted policy is consistent with an adopted administrative instrument that sets minimum requirements, and the summary says it is not legislation. Near-duplicate search found no Victorian record on master.

Quoted source text — title: Administrative Guideline for the safe and responsible use of Generative Artificial Intelligence in the Victorian Public Sector | dates: This guideline was endorsed by the Victorian Secretaries Board (VSB) on 24 September 2024 and made by the Secretary, Department of Premier and Cabinet, on 27 November 2024. Updated 12 February 2025 | force: This guideline sets out minimum requirements for the use of Generative AI in the VPS. Under section 36A(3) of the Public Administration Act 2004, if a public service body or a public entity to which the guideline has been issued operates, or intends to operate, in a manner that is inconsistent with this guideline, the relevant public service body Head or public entity Head must provide written reasons for doing so to the Secretary, Department of Premier and Cabinet.

Near-matches: none.

Evidence: evidence/vic.txt, evidence/vic.html


### AU-SA-RESPONSIBLE-AI-POLICY-2026: APPROVED (new)
Official URL: https://treasury.sa.gov.au/Our-services/ict-digital-cyber-security/policies-and-guidelines/artificial-intelligence/Responsible-AI-Policy.pdf

Opened the official PDF on treasury.sa.gov.au and the listing page. PDF title Responsible AI Policy, DTF/P13.1, Across Government Policy. Document control: Approved date 24/12/2026, Compliance Mandatory, Version 1.0. Summary describes mandatory across-government requirements and says it is not legislation. publicationDate 2026-12-24 is the approval date printed in the document; no separate publication date is shown. No duplicate.

Quoted source text — title: Responsible AI Policy DTF/P13.1 Across Government Policy | dates: Approved date 24/12/2026 | Original date of approval 24/12/2026 | Compliance Mandatory | Version 1.0 | six_months: Agencies must have an approved and published agency AI policy within 6 months of this policy taking effect.

Near-matches: none.

Evidence: evidence/sa_resp.txt, evidence/sa_page.txt


### AU-SA-AI-ETHICS-POLICY-2026: APPROVED (new)
Official URL: https://treasury.sa.gov.au/__data/assets/pdf_file/0004/1194340/AI_Ethics_Policy.pdf

Opened the official PDF on treasury.sa.gov.au. Title AI Ethics Policy, DTF/P9.2. Document control: Version 2.0, Approved date 24/12/2026, Original date of approval 10/10/2025, Compliance Mandatory. Text says it updates and extends the former Artificial Intelligence Ethics Policy DTF/P9.1. Summary matches mandatory agency requirements and says it is not legislation. No master record of DTF/P9.1 or this policy.

Quoted source text — title: AI Ethics Policy DTF/P9.2 Across Government Policy | dates: Approved date 24/12/2026 | Original date of approval 10/10/2025 | Compliance Mandatory | Version 2.0 | predecessor: This policy updates and extends the former Artificial Intelligence Ethics Policy DTF/P9.1

Near-matches (not duplicates): AU-NSW-AI-OPERATIONAL-POLICY-2026 (Summary says it replaces the NSW AI Ethics Policy; different jurisdiction and document from SA AI Ethics Policy DTF/P9.2. The former SA DTF/P9.1 is not a master record.)

Evidence: evidence/sa_eth.txt, evidence/sa_page.txt


### AU-TAS-RESPONSIBLE-AI-POLICY-2026: APPROVED (new)
Official URL: https://www.dpac.tas.gov.au/government-information/governance-ministerial/policies-and-guidelines

Direct curl of dpac.tas.gov.au returned a Cloudflare challenge (HTTP 403). The same official listing and the Part 2 PDF opened via webFetch. Listing title: Policy for the Responsible Use of Artificial Intelligence in the Tasmanian Government, in four parts. Part 2 is dated July 2026 | Version 1.0 and includes Mandatory Requirements and Recommendations. Summary says the employee requirements combine mandatory requirements and recommendations, and that it is administrative policy, not legislation. publicationDate 2026-07 matches the July 2026 date on Part 2. sourceUrl is the official listing page, which shows the title. No duplicate.

Quoted source text — listing: Policy for the Responsible Use of Artificial Intelligence in the Tasmanian Government. This policy establishes a consistent, whole-of-government baseline for the ethical, transparent and safe use of AI. | pdf: Policy for the responsible use of artificial intelligence in the Tasmanian Government Part 2 – Requirements for employees July 2026 | Version 1.0 | force: It includes: Mandatory Requirements; Recommendations

Near-matches: none.

Evidence: evidence/tas_wf.md, evidence/tas_p2_wf.md


### AU-ACT-AI-POLICY-2025: APPROVED (new)
Official URL: https://www.act.gov.au/open/act-government-artificial-intelligence-policy

Direct curl of act.gov.au returned HTTP 403. The official policy page and the linked policy PDF opened via webFetch. Page title ACT Government Artificial Intelligence Policy, managed by Digital Canberra, last updated 17 March 2026. PDF: ACT Government Artificial Intelligence Policy, Version 1.0. May 2025. Policy uses mandatory language (directorates must identify four responsible officers; must provide bi-annual summaries). Summary matches and says it is administrative policy, not legislation. publicationDate 2025-05 matches May 2025. No duplicate, including no older ACT version on master.

Quoted source text — page: ACT Government Artificial Intelligence Policy. This page is managed by: Digital Canberra Last updated: 17 March 2026 | pdf: ACT Government Artificial Intelligence Policy Version 1.0. May 2025 | force: Directorates must identify four ‘responsible officers’ ... To comply with the policy, directorates must provide bi-annual summaries of their AI initiatives to the ACT AI Advisory Group for inclusion in an AI register.

Near-matches (not duplicates): AU-WA-AI-POLICY-2026 (Title similarity only (government AI policy). Western Australia, different document.)

Evidence: evidence/act_wf.md, evidence/act_pdf_wf.md


### AU-NT-AI-ASSURANCE-FRAMEWORK-2025: APPROVED (new)
Official URL: https://dcdd.nt.gov.au/publications/artificial-intelligence-assurance-framework

Opened dcdd.nt.gov.au framework page. Title Artificial Intelligence Assurance Framework, dated November 2025. It provides ethics principles, a self-assurance assessment and a quick risk assessment for NT Government agencies or government owned corporations, with stronger controls for medium and high risk. The related policy page opened via webFetch and says the AI policy requires use to align with the framework's ethics principles and assessment of AI systems with a tangible impact. Summary matches and says public-sector administrative policy, not legislation. Status Adopted policy matches master's treatment of the WA policy and assurance framework. publicationDate 2025-11 matches November 2025. No duplicate. AU-WA-AI-POLICY-2026 is a title near-match only.

Quoted source text — framework: The Northern Territory (NT) Government Artificial Intelligence (AI) Assurance Framework (November 2025) outlines guidelines for the responsible use of AI in government | use: The framework is to be used when NT Government agencies or government owned corporations are designing, building or using AI-enabled systems. | policy: align with the AI ethics principles outlined in the AI Assurance Framework. AI systems that have a tangible impact on government services, operations or the public must be assessed against the AI Assurance Framework.

Near-matches (not duplicates): AU-WA-AI-POLICY-2026 (Title contains 'Assurance Framework', but it is the WA policy and assurance framework, not the NT framework.)

Evidence: evidence/nt.txt, evidence/nt_pol_wf.md


## Validation

```
base parses True; dryrun parses True
base sha256 f4670d39583989c387f4aab0d80141dcea050f6a007903c69524501be21fe8a7
dryrun sha256 976af46068a27237a9fa29a340528fd9feb579c0d030c62930f60edbccaef8ae
base roundtrip indent=2 ensure_ascii=False trailing newline True
dryrun roundtrip indent=2 ensure_ascii=False trailing newline True
dryrun trailing newline True
duplicate ids dryrun 0
duplicate ids base 0
statuses not allowed []
all statuses allowed True
new ids ['CN-NPCSC-AI-LAW-DRAFT-2026', 'AU-SA-RESPONSIBLE-AI-POLICY-2026', 'AU-SA-AI-ETHICS-POLICY-2026', 'AU-NSW-CYBER-SECURITY-POLICY-2026', 'AU-TAS-RESPONSIBLE-AI-POLICY-2026', 'AU-NT-AI-ASSURANCE-FRAMEWORK-2025', 'AU-ACT-AI-POLICY-2025', 'AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024']
new ids == approved True
removing added ids leaves master id sequence True
every master record identical True
no records removed True
protected records (1429) unchanged True ; protected count after 1429
no reserved id added True
item count 1808 -> 1816 rise 8 approved 8 rise only by approved True
sources 335 -> 343
existing sources prefix kept True
lastChecked same True
cybersecurityCatalog same True
top-level keys unchanged True
NEW CN-NPCSC-AI-LAW-DRAFT-2026 | sourceUrl True | status Proposed | history 1 | added-entry True | jur China | topic form True
NEW AU-SA-RESPONSIBLE-AI-POLICY-2026 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · South Australia | topic form True
NEW AU-SA-AI-ETHICS-POLICY-2026 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · South Australia | topic form True
NEW AU-NSW-CYBER-SECURITY-POLICY-2026 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · New South Wales | topic form True
NEW AU-TAS-RESPONSIBLE-AI-POLICY-2026 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · Tasmania | topic form True
NEW AU-NT-AI-ASSURANCE-FRAMEWORK-2025 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · Northern Territory | topic form True
NEW AU-ACT-AI-POLICY-2025 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · Australian Capital Territory | topic form True
NEW AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024 | sourceUrl True | status Adopted policy | history 1 | added-entry True | jur Australia · Victoria | topic form True
placement check:
CN-NPCSC-AI-LAW-DRAFT-2026 pred US-FR-2026-26468 pred>= True succ SG-CSA-SPF-AGENTIC-OFFENSIVE-ADVISORY-2026 succ< True
AU-NSW-CYBER-SECURITY-POLICY-2026 pred AU-SA-AI-ETHICS-POLICY-2026 pred>= True succ AU-TAS-RESPONSIBLE-AI-POLICY-2026 succ< True
AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024 pred AU-ACT-AI-POLICY-2025 pred>= True succ CYBERLAW-FR-LOI-2026-1234-RESILIENCE-CYBERSECURITE succ< True
AU-SA-RESPONSIBLE-AI-POLICY-2026 pred FR-RESILIENCE-CYBERSECURITY-BILL-2024 pred>= True succ AU-SA-AI-ETHICS-POLICY-2026 succ< True
AU-SA-AI-ETHICS-POLICY-2026 pred AU-SA-RESPONSIBLE-AI-POLICY-2026 pred>= True succ AU-NSW-CYBER-SECURITY-POLICY-2026 succ< True
AU-TAS-RESPONSIBLE-AI-POLICY-2026 pred AU-NSW-CYBER-SECURITY-POLICY-2026 pred>= True succ AU-NT-AI-ASSURANCE-FRAMEWORK-2025 succ< True
AU-ACT-AI-POLICY-2025 pred AU-NT-AI-ASSURANCE-FRAMEWORK-2025 pred>= True succ AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024 succ< True
AU-NT-AI-ASSURANCE-FRAMEWORK-2025 pred AU-TAS-RESPONSIBLE-AI-POLICY-2026 pred>= True succ AU-ACT-AI-POLICY-2025 succ< True
dedupe CN-NPCSC-AI-LAW-DRAFT-2026 id in base False url None title None
dedupe AU-NSW-CYBER-SECURITY-POLICY-2026 id in base False url None title None
dedupe AU-VIC-GENERATIVE-AI-ADMIN-GUIDELINE-2024 id in base False url None title None
dedupe AU-SA-RESPONSIBLE-AI-POLICY-2026 id in base False url None title None
dedupe AU-SA-AI-ETHICS-POLICY-2026 id in base False url None title None
dedupe AU-TAS-RESPONSIBLE-AI-POLICY-2026 id in base False url None title None
dedupe AU-ACT-AI-POLICY-2025 id in base False url None title None
dedupe AU-NT-AI-ASSURANCE-FRAMEWORK-2025 id in base False url None title None
```
