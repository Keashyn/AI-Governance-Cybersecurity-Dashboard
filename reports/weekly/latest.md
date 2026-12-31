# Weekly curation 2026-12-31 run 9: 7 additions, 4 updates, 2 held

Items go from 1,801 to 1,808, and sources from 328 to 335. Base master is 6640f90903a59814b417e41ff117387eda007edf. No US-FR-, CYBERLAW- or CYBERSTANDARD- record is touched (1,429 protected records unchanged). No 1 Jan 2027 status transitions were applied. Full report: reports/weekly/curation-2026-12-31-run-9.md. This PR also includes factual count/hash corrections to reports/weekly/curation-2026-12-17-run-8.md.
The ingest-fix commits (8a14cf4, PR #40, 6640f90) changed only protected records and were left as on master.

## Added

- **Vietnam · VN-DATA-SECURITY-LAW-39-2026**: [Law on Data Security (Luật An ninh dữ liệu, Law No. 39/2026/QH16)](https://congbao.chinhphu.vn/van-ban/luat-so-39-2026-qh16-472133.htm). Enacted; publicationDate 2026-11-20; effectiveDate 2027-07-01.
- **South Korea · KR-PIPC-PIPA-DECREE-AI-CONSULTATION-2026**: [개인정보 보호법 시행령 일부개정령(안) 입법예고 (Notice No. 2026-152 — Draft Amendment to the PIPA Enforcement Decree on AI Development Special-Case Criteria)](https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS061&nttId=12665). Consultation; publicationDate 2026-11-23; effectiveDate —.
- **Japan · JP-CAO-AI-INSTITUTIONAL-WG-CONSULTATION-2026**: [人工知能戦略専門調査会 制度の在り方検討ワーキンググループとりまとめ（案）に関する御意見の募集について (Public Consultation on the Draft Report of the Working Group on Institutional Frameworks under the AI Strategy Expert Committee)](https://www8.cao.go.jp/cstp/stmain/20261218ai.html). Consultation; publicationDate 2026-12-18; effectiveDate —.
- **Singapore · SG-CSA-SPF-AGENTIC-OFFENSIVE-ADVISORY-2026**: [Joint Advisory by the Singapore Police Force (SPF) and the Cyber Security Agency of Singapore (CSA) on the Use of Agentic Offensive Frameworks Such as ARTEX (AD-2026-021)](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/). Guidance; publicationDate 2026-12-27; effectiveDate —.
- **Australia · Western Australia · AU-WA-AI-POLICY-2026**: [WA Government Artificial Intelligence Policy and Assurance Framework (Policy v4)](https://www.wa.gov.au/government/publications/wa-government-artificial-intelligence-policy-and-assurance-framework). Adopted policy; publicationDate 2026-12-22; effectiveDate —.
- **Canada · CA-PS-CYBER-RESILIENCE-ACTION-PLAN-2026**: [Action Plan to Strengthen Canadian Cyber Resilience](https://www.publicsafety.gc.ca/cnt/ntnl-scrt/cbr-scrt/ctn-pln-strngthn-cybr-rslnc-en.aspx). Adopted policy; publicationDate 2026-12-15; effectiveDate —.
- **Canada · CA-CCCS-AI-CRYPTOGRAPHIC-THREATS-2026**: [Advances in artificial intelligence reinforce the need to prepare for future cryptographic threats](https://www.cyber.gc.ca/en/guidance/advances-artificial-intelligence-reinforce-need-prepare-future-cryptographic-threats). Guidance; publicationDate 2026-12-05; effectiveDate —.

## Materially changed

- **United States · Pennsylvania · US-PA-SB806-AI-DECEPTIVE-ADVERTISING-2026**: [Artificial Intelligence Deceptive Advertising Act (Act No. 99 of 2026, SB 806)](https://www.palegis.us/statutes/unconsolidated/law-information?ActNum=0099.&SessInd=0&SessYr=2026). In force; publicationDate 2026-10-22; effectiveDate 2026-12-21. Changed: status, summary, history.
- **France · FR-RESILIENCE-CYBERSECURITY-BILL-2024**: [Loi n° 2026-1234 du 23 décembre 2026 relative à la résilience des infrastructures critiques et au renforcement de la cybersécurité](https://www.senat.fr/dossier-legislatif/pjl24-033.html). Enacted; publicationDate 2026-12-24; effectiveDate —. Changed: title, instrumentType, status, publicationDate, summary, history.
- **Canada · CA-C22-LAWFUL-ACCESS-2026**: [Bill C-22, An Act respecting lawful access (Lawful Access Act, 2026)](https://www.parl.ca/legisinfo/en/bill/45-1/c-22). Enacted; publicationDate 2026-03-12; effectiveDate —. Changed: instrumentType, status, summary, history.
- **United States · New York · US-NY-A6578-2026**: [Artificial intelligence training data transparency act (A 6578-B / S 6955-A, Chapter 507 of 2026)](https://nyassembly.gov/leg/?default_fld=&leg_video=&bn=A06578&term=2025&Summary=Y&Actions=Y&Text=Y). In force; publicationDate 2026-12-19; effectiveDate 2026-12-19. Changed: regulator, title, instrumentType, status, publicationDate, effectiveDate, topic, summary, history.

## Checked without change

No candidates were checked as no-ops. AU-DIGITAL-DUTY-OF-CARE-BILL-2026 was checked and held as NEEDS_REVIEW, so its master record is unchanged.

## Held for review (NEEDS_REVIEW)

- **AU-DIGITAL-DUTY-OF-CARE-BILL-2026**: Partial commencement: under s. 2 of Act No. 117/2026, Schedules 1 and 4 commenced on 3 Dec 2026 while the Digital Duty of Care (Schedules 2–3) commences on 2 Dec 2027. Neither agents/PROMPTS.md nor master defines a partial-commencement convention, and Keashyn has not yet answered this Run-8 hold (In force / 2026-12-03 vs Enacted / 2027-12-02).
- **US-NY-S6954-2026**: Title mismatch with statutory text: enactment as Chapter 573 of 2026 (19 Dec 2026; § 3 effective 180th day -> Enacted) is verified, but S 6954-B § 1 enacts the short title as the 'Stop Deepfakes Act' (Article 45-C). 'Digital Content Provenance Act' appears only in the Governor's press release. Also the candidate URL /amendment/B timed out while the canonical /S6954 page opened cleanly.

## Rejected

None.

## Flags

- **New jurisdiction string 'Australia · Western Australia':** used by AU-WA-AI-POLICY-2026, following master precedent ('Australia · New South Wales' and 'Australia · Queensland') and PR #34.

## Could not be checked

- **Légifrance (JORFTEXT000055332485):** HTTP 403 to curl and webFetch (promulgation verified on senat.fr; status kept Enacted).
- **NY Senate /S6954/amendment/B:** timed out on webFetch (verified via canonical /S6954 and nyassembly.gov).
- **Federal Register / US-FR ingest:** not scanned.

## Coverage limits

This run verified only the 13 researcher candidates; it is not an exhaustive jurisdiction sweep. A missing record is not evidence that no instrument exists.

## Merge notes

- No open pull requests at run time.
- All validation checks passed. Nothing is merged or deployed.
