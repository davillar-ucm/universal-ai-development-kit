# Security: compliance

For when the developer names SOC 2, ISO 27001, ISO 27701 or the GDPR, or asks what to do with personal data.

The kit reports what the code does. It never says that a project complies or is certified: an auditor or a lawyer decides that, with evidence that is not in the repository. Say this once, at the start of the report.

## What the code can show

| Topic | Look for | Test that confirms it |
|---|---|---|
| Map of personal data | Each field, why it is needed, where it is stored, who receives it, and when it is deleted. Include logs, analytics, emails, backups and model providers | Create an invented person, use the product, and search for their name everywhere |
| Access and export | A person can get their data in a common format | Export the invented person and compare with the map |
| Deletion | It reaches every place in the map. What the law or the accounts force you to keep is separated and has a date | Delete the person and search again |
| Retention | Something deletes what has expired, by itself | Create an old record and run the job |
| Minimization | Fields that nobody uses, and personal data in logs or in URLs | `secrets.md` and `operations.md` have the searches |
| Access control | Who reads personal data, and whether it is recorded | `access.md` |
| Encryption | In transit, at rest and in the backups | Configuration of the server, the database and the storage |
| Change control | Review and tests before production, and who can skip them | Branch rules and the CI history |

## What it cannot show

| Framework | Edition in force | Outside the code |
|---|---|---|
| [SOC 2](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | 2017 criteria, with the points of focus revised in 2022. A new revision is under consultation | Governance, suppliers, evidence over months, the auditor's report |
| [ISO/IEC 27001](https://committee.iso.org/standard/27001) | 2022, with the 2024 amendment | The management system, risk treatment, internal audits, people |
| [ISO/IEC 27701](https://committee.iso.org/standard/27701) | 2025, which stands on its own. The 2019 edition is withdrawn | The privacy management system, roles, contracts |
| [GDPR](http://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.03/DOC_1) | Regulation (EU) 2016/679 | Legal basis, notices, contracts with processors, notifying a breach |

Check that the edition is still current before you quote it. The ISO texts are paid, so do not cite the content of a control that you have not read.

## Report

One table: topic, what the code does with its evidence, what is missing, and who has to finish it (code, provider, organization or legal advice). Order it by the risk to people, not by the order of the standard.

---
Our own wording. Reviewed on 2026-12-30.
