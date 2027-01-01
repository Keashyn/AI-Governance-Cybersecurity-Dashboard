# Curation report: 2027-01-01 run 15: 4 additions, 0 updates, 2 held

Base master 4e00489dd7a31f39903710eba1eb1fded9bbb4a6 ('Update official AI policy register', 2027-01-01 14:52 CST): 1,840 items, 351 sources.
PR #50 merged as 0240adae. Master then moved through 9c481321 and 4e00489d. Since 0240adae, CYBERLAW-DE-DIGITALE-IDENTITAETENGESETZ-2026 was added and six protected records changed, so the protected count is now 1,445.
Input: /workspace/research/research-pass-2027-01-01-run-15.json. Six new candidates were verified. US-NY-S8828-2026 was in the input as an update and was excluded; it stays held and unchanged.
Result: 4 new records APPROVED, 0 updates, 2 NEEDS_REVIEW, 0 REJECTED. Items 1,840 → 1,844; sources 351 → 355.
Base data.json sha256 91a1c2a4a040c334f5e4b2e79baf7998b16c09d4d57c96289a1cd6324ae0c366; prepared data.json sha256 9b78e4940a4087d0a9eda743807f24b657c43f0388e90dfd303eafd8f3443f27.
Pull request PR_NUMBER_PLACEHOLDER on branch weekly-curation/2027-01-01-run-15 against master 4e00489dd7a31f39903710eba1eb1fded9bbb4a6 is open, awaiting Keashyn's review, and not merged.

Each new record carries one history entry dated 2027-01-01 ('Added after verification against the official source (...)'), and the researcher's history for new records is not carried over. No candidate field was silently corrected. No US-FR-, CYBERLAW- or CYBERSTANDARD- record was added, changed or removed (1,445 protected records are unchanged).

## Records added

- **United States · New York · US-NY-S9408-2026**: [Prohibition on chatbot toys (S09408A / A11144-B, Chapter 416 of 2026)](https://nyassembly.gov/leg/?Actions=Y&Summary=Y&Text=Y&bn=S09408&default_fld=&leg_video=&term=2025). Enacted; publicationDate 2026-11-24; effectiveDate 2027-02-22.
- **Singapore · SG-DIGITAL-INFRASTRUCTURE-ACT-2026**: [Digital Infrastructure Act 2026 (Act 25 of 2026)](https://sso.agc.gov.sg/Acts-Supp/25-2026/Published/20261110). Enacted; publicationDate 2026-11-10; effectiveDate —.
- **United States · Illinois · US-IL-SB315-2026**: [Artificial Intelligence Safety Measures Act (SB 315, Public Act 104-0538)](https://www.ilga.gov/ftp/Public%20Acts/104/104-0538.htm). In force; publicationDate 2026-07-06; effectiveDate 2027-01-01.
- **South Korea · KR-AI-DATA-CENTER-SPECIAL-ACT-2026**: [인공지능 데이터센터 산업 진흥에 관한 특별법 (Special Act on the Promotion of the AI Data Center Industry, Act No. 21759)](https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=286707). Enacted; publicationDate 2026-06-09; effectiveDate 2027-03-10.

## Records materially changed

None. US-NY-S8828-2026 was excluded and left unchanged.

## Checked without change

US-NY-S8828-2026 was excluded by the assignment and stays held. It was not changed.

## Held for review (NEEDS_REVIEW)

- **Brazil · BR-PL846-2026** (new; https://www25.senado.leg.br/web/atividade/materias/-/materia/172838): Opened the official Senate page and movements. PL 846/2026, Senator Marcio Bittar, ementa Institui a Lei de Governança de Inteligência Artificial no Setor Público. Current status AGUARDANDO DESPACHO dated 02/03/2026, and on 22/12/2026 the Senate recorded that it continues to proceed under art. 332. Proposed is consistent with a pending bill. Master has one Brazilian Proposed bill, BR-PL2338-2023, but that bill is in the Chamber of Deputies under urgency, not awaiting dispatch in the Senate. No master Proposed bill is at the same stage, so this is held.
- **Brazil · BR-PL931-2026** (new; https://www25.senado.leg.br/web/atividade/materias/-/materia/172900): Opened the official Senate page and movements. PL 931/2026, Senadora Dra. Eudócia, presented/autuated 04/03/2026. Current status 22/12/2026 AGUARDANDO DESIGNAÇÃO DO RELATOR, after the previous rapporteur's term ended with the legislature. Proposed is consistent with a pending bill. The only Brazilian Proposed bill on master, BR-PL2338-2023, is at a later Chamber stage. No master Proposed bill is awaiting designation of a rapporteur, so this is held.

## Rejected

None.

## Orchestrator focus points

1. **US-IL-SB315-2026:** "Section 99. Effective date. This Act takes effect January 1, 2027." Status page: "Effective Date January 1, 2027" and Public Act 104-0538. Section 18 begins January 1, 2027. Section 10 framework and audits begin January 1, 2028. Treated as later duties within an Act that took effect on 1 January 2027, not partial commencement.
2. **US-NY-S9408-2026:** "11/24/2026 SIGNED CHAP.416". "§ 2. This act shall take effect on the ninetieth day after it shall have become a law". That day is 22 February 2027, so Enacted.
3. **SG-DIGITAL-INFRASTRUCTURE-ACT-2026:** live SSO page opened. "Uncommenced". "passed by Parliament on 7 October 2026 and assented to by the President on 29 October 2026". "Published in Acts Supplement on 10 Nov 2026". Comes into operation on a date appointed by the Minister.
4. **KR-AI-DATA-CENTER-SPECIAL-ACT-2026:** "[시행 2027. 3. 10.] [법률 제21759호, 2026. 6. 9., 제정]". Enacted.
5. **Brazil:** both bills are pending and Proposed, but master has no Proposed bill at the same Senate stage. Held.
6. **Labels and duplicates:** all six jurisdiction labels already exist on master. No duplicate by id or normalized title. The NY Assembly URL matches other bills only if the query string is ignored; the bill number in the query differs.

## Questions for Keashyn

- For BR-PL846-2026 and BR-PL931-2026, is BR-PL2338-2023 enough precedent, or must the procedural stage itself match?
- Illinois SB 315: confirm that later Section 10 duties beginning 1 January 2028 do not make In force / 2027-01-01 a judgment call.

## Jurisdictions or feeds that could not be checked

- **ilga.gov:** direct curl failed certificate verification. The Public Act and bill status opened through another fetch.
- **Federal Register / US-FR ingest:** not scanned (maintained by workflow scripts).

## Coverage limits

This run verified only the 6 assigned candidates. US-NY-S8828-2026 was not verified for inclusion. Absence of a record is not evidence that no instrument exists.

## Decisions

### US-IL-SB315-2026: APPROVED (new)

Opened the official Public Act and bill status. Public Act 104-0538, Governor Approved 7/06/2026, Effective Date January 1, 2027. Section 99 says the Act takes effect January 1, 2027. Section 18 disclosure duties begin January 1, 2027. Section 10 framework and audit duties begin January 1, 2028. Those later dates are compliance start dates inside an Act that itself takes effect on 1 January 2027, and the summary discloses them. This is not partial commencement of the Act, so status In force and effectiveDate 2027-01-01 are not treated as a judgment call.

Quoted source text — act: Public Act 0538 104TH GENERAL ASSEMBLY | status: 7/06/2026 Senate Governor Approved; Effective Date January 1, 2027; Public Act 104-0538 | section99: Section 99. Effective date. This Act takes effect January 1, 2027. | section18: beginning January 1, 2027, no large frontier developer may develop, deploy, or operate a frontier model, in whole or in part in this State, without having a current disclosure statement filed with the Agency and paying the required fee. | section10: Beginning January 1, 2028, a large frontier developer shall write, implement, comply with, and clearly and conspicuously publish on its website a frontier AI framework | audit: Beginning on January 1, 2028 or 90 days after a developer first qualifies as a large frontier developer, whichever is later, a large frontier developer shall annually retain a third party to perform an independent audit

### US-NY-S9408-2026: APPROVED (new)

NY Assembly page shows 11/24/2026 SIGNED CHAP.416. Section 2 says the act takes effect on the ninetieth day after it becomes a law. The ninetieth day after 24 November 2026 is 22 February 2027, which is still in the future, so status Enacted and effectiveDate 2027-02-22 are correct. The query-stripped URL matches other nyassembly.gov bill pages, but the bn=S09408 query identifies this bill, and no record has the same bill or title.

Quoted source text — enacted: 11/24/2026 SIGNED CHAP.416; APPROVAL MEMO.14 | effective: § 2. This act shall take effect on the ninetieth day after it shall have become a law and shall expire and be deemed repealed 5 years after such effective date.

### SG-DIGITAL-INFRASTRUCTURE-ACT-2026: APPROVED (new)

Opened the live Singapore Statutes Online page. It is marked Uncommenced and AS PUBLISHED. The gazette text says the Act was passed by Parliament on 7 October 2026 and assented to by the President on 29 October 2026, and it was published in the Acts Supplement on 10 Nov 2026. Section 1 says it comes into operation on a date that the Minister appoints by notification in the Gazette. No commencement date is shown, so Enacted with effectiveDate — is correct.

Quoted source text — status: Uncommenced; AS PUBLISHED | publication: Published in Acts Supplement on 10 Nov 2026 | assent: The following Act was passed by Parliament on 7 October 2026 and assented to by the President on 29 October 2026 | commencement: 1. This Act is the Digital Infrastructure Act 2026 and comes into operation on a date that the Minister appoints by notification in the Gazette.

### KR-AI-DATA-CENTER-SPECIAL-ACT-2026: APPROVED (new)

Opened law.go.kr. The page shows [시행 2027. 3. 10.] [법률 제21759호, 2026. 6. 9., 제정]. Supplementary provision Article 1 says the Act takes effect on the day nine months have elapsed after promulgation. The official page gives that date as 10 March 2027, which is in the future, so Enacted is correct.

Quoted source text — header: [시행 2027. 3. 10.] [법률 제21759호, 2026. 6. 9., 제정] | commencement: 제1조(시행일) 이 법은 공포 후 9개월이 경과한 날부터 시행한다. | preparation: 제2조(법 시행을 위한 준비행위) 과학기술정보통신부장관은 이 법 시행을 위하여 필요하다고 인정하는 경우에는 이 법 시행 전에 제9조에 따른 전담기관을 지정할 수 있다.

### BR-PL846-2026: NEEDS_REVIEW (new)

Opened the official Senate page and movements. PL 846/2026, Senator Marcio Bittar, ementa Institui a Lei de Governança de Inteligência Artificial no Setor Público. Current status AGUARDANDO DESPACHO dated 02/03/2026, and on 22/12/2026 the Senate recorded that it continues to proceed under art. 332. Proposed is consistent with a pending bill. Master has one Brazilian Proposed bill, BR-PL2338-2023, but that bill is in the Chamber of Deputies under urgency, not awaiting dispatch in the Senate. No master Proposed bill is at the same stage, so this is held.

Quoted source text — status: Estado atual: 02/03/2026 - AGUARDANDO DESPACHO | later: 22/12/2026 A proposição continua a tramitar, nos termos do art. 332 do Regimento Interno. | ementa: Institui a Lei de Governança de Inteligência Artificial no Setor Público

### BR-PL931-2026: NEEDS_REVIEW (new)

Opened the official Senate page and movements. PL 931/2026, Senadora Dra. Eudócia, presented/autuated 04/03/2026. Current status 22/12/2026 AGUARDANDO DESIGNAÇÃO DO RELATOR, after the previous rapporteur's term ended with the legislature. Proposed is consistent with a pending bill. The only Brazilian Proposed bill on master, BR-PL2338-2023, is at a later Chamber stage. No master Proposed bill is awaiting designation of a rapporteur, so this is held.

Quoted source text — status: Estado atual: 22/12/2026 - AGUARDANDO DESIGNAÇÃO DO RELATOR | presented: 2026-03-04 Autuado o Projeto de Lei nº 931/2026. O projeto vai à publicação. | ementa: Dispõe sobre os princípios éticos, diretrizes de governança, requisitos de transparência e mecanismos de controle aplicáveis ao uso de sistemas de Inteligência Artificial (IA) na área da saúde

## Validation

```
master 4e00489dd7a31f39903710eba1eb1fded9bbb4a6
master data.json sha256 91a1c2a4a040c334f5e4b2e79baf7998b16c09d4d57c96289a1cd6324ae0c366
prepared data.json sha256 9b78e4940a4087d0a9eda743807f24b657c43f0388e90dfd303eafd8f3443f27
base, prepared data and patch parse True
data.json roundtrip indent=2 ensure_ascii=False trailing newline True
data.prepared.json roundtrip indent=2 ensure_ascii=False trailing newline True
approved-patch.json roundtrip indent=2 ensure_ascii=False trailing newline True
no duplicate ids True
all statuses allowed True
added ids == approved new ids True
removing added ids leaves master id sequence True
no records removed True
every master record identical True
protected records master 1445; prepared 1445
protected records identical True
excluded US-NY-S8828-2026 unchanged True
held Brazil records absent True
items 1840 -> 1844; sources 351 -> 355
item count rose only by approved new records True
existing sources kept and only new urls added True
other top-level data unchanged True
US-IL-SB315-2026 natural descending slot index 12, predecessor SG-DIGITAL-INFRASTRUCTURE-ACT-2026, successor KR-AI-DATA-CENTER-SPECIAL-ACT-2026 True
US-IL-SB315-2026 matches candidate except standard history True
US-IL-SB315-2026 one standard first history entry naming official source True
US-IL-SB315-2026 sourceUrl present True
US-NY-S9408-2026 natural descending slot index 10, predecessor AU-SA-AI-ETHICS-POLICY-2026, successor SG-DIGITAL-INFRASTRUCTURE-ACT-2026 True
US-NY-S9408-2026 matches candidate except standard history True
US-NY-S9408-2026 one standard first history entry naming official source True
US-NY-S9408-2026 sourceUrl present True
SG-DIGITAL-INFRASTRUCTURE-ACT-2026 natural descending slot index 11, predecessor US-NY-S9408-2026, successor US-IL-SB315-2026 True
SG-DIGITAL-INFRASTRUCTURE-ACT-2026 matches candidate except standard history True
SG-DIGITAL-INFRASTRUCTURE-ACT-2026 one standard first history entry naming official source True
SG-DIGITAL-INFRASTRUCTURE-ACT-2026 sourceUrl present True
KR-AI-DATA-CENTER-SPECIAL-ACT-2026 natural descending slot index 13, predecessor US-IL-SB315-2026, successor CYBERLAW-FR-LOI-2026-1234-RESILIENCE-CYBERSECURITE True
KR-AI-DATA-CENTER-SPECIAL-ACT-2026 matches candidate except standard history True
KR-AI-DATA-CENTER-SPECIAL-ACT-2026 one standard first history entry naming official source True
KR-AI-DATA-CENTER-SPECIAL-ACT-2026 sourceUrl present True
diff added lines 96; removed lines 0
diff has no deletions True
ALL VALIDATION CHECKS PASSED
```
