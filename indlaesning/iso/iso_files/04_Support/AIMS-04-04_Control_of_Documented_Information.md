Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

Control of Documented Information

| Document ID | AIMS-04-04 |
|---|---|
| Title | Control of Documented Information |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clause 7.5 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This procedure sets the rules for creating, approving, publishing, protecting, retaining and disposing of AIMS documents and records. It ensures that the right version is available to the people who need it, that records prove what was done, and that CBS meets its archiving obligations as a public body.

# 2  Scope

It applies to all documents listed in the AIMS folder structure (AIMS-00-01 to AIMS-12-02), to records produced by AIMS processes (for example completed impact assessments, risk registers, logs, training records), and to external documents the AIMS relies on (standards, legislation, supplier documentation). Where the information security or privacy management system already controls a record (for example security logs), that control applies and is referred to here.

# 3  References

- ISO/IEC 42001:2023 clause 7.5 (general, creating and updating, control of documented information).

- Archives Act 2026 (Archiefwet 2026), in force from 1 January 2027, replacing the Archives Act 1995; transfer of records for permanent retention to an archive repository after 10 years instead of 20; Archives Decree 2026 [verify transitional rules].

- CBS selection list (selectielijst) for its records [confirm current version and whether it covers AIMS records].

- BIO2 v1.3 – information classification, access control, logging and backup.

- GDPR/UAVG – storage limitation for personal data in records; Open Government Act (Woo).

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Document: information that describes how things should be done (policy, procedure, template), maintained and versioned. Record: evidence of what was done (a completed template, log, minutes), retained and not changed after completion.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AIMS Manager | Owns this procedure; maintains the master list of AIMS documents; checks format, IDs and cross-references; publishes approved versions. |
| Document owner (role named on each front page) | Keeps content correct; initiates reviews; drafts changes. |
| Approver (role named on each front page) | Approves new versions. |
| Record owner | Creates records completely and on time; stores them in the designated location. |
| [Information management / records officer – confirm] | Applies the selection list; manages retention, transfer and destruction; maintains the DMS. |
| CISO / DPO | Advise on classification, access and personal data in records. |

# 6  Procedure

## 6.1  Identification and description

- Documents use the ID format AIMS-XX-YY, where XX is the folder number and YY the sequence number, as in the folder structure. IDs are never reused.

- Records use a prefix and sequence: RDR-[system ID] (resource records), IA-[system ID]-[year] (impact assessments), INC-[year]-[nnn] (incidents), NC-[year]-[nnn] (nonconformities), CI-[nn] (improvements), AUD-[year]-[nn] (audits) [align with other sessions].

- Each document has a front page with title, ID, version, status, owner, approver, classification and date, plus a document control table and the footer “[Document ID] | v0.1 | Illustrative model document – not an official CBS publication” during the build phase.

## 6.2  Format and media

AIMS documents are written in English with British spelling, using the CBS AIMS Word template (A4, Calibri 11 pt, numbered headings, shaded table headers, “Page X of Y”). Approved versions are published as PDF; the editable Word file is kept in the DMS. Records may be in any suitable format (form, database export, log file) provided they are legible, dated and attributable. Public versions of selected documents (for example an AI Policy summary) may be produced in Dutch.

## 6.3  Review and approval

| Document type | Reviewed by | Approved by | Review cycle |
|---|---|---|---|
| AI Policy (AIMS-02-01) | AIMS Manager; AIGB | Director-General (DG) | Annual |
| Manual, scope, SoA, risk methodology | AIMS Manager; AI Risk and Ethics Officer | AIGB | Annual |
| Procedures and policies (e.g. AIMS-07-01, AIMS-08-01) | Owner; affected roles; DPO/CISO where relevant | AIGB or role named on front page | Every [2 years] or on change |
| Templates and registers | Owner; AIMS Manager | Owner | On change |
| Records | Not reviewed as documents; checked in audits | Per process (e.g. AIGB for impact assessments) | n/a |

## 6.4  Version control and changes

- Drafts are numbered 0.1, 0.2 …; the first approved version is 1.0; editorial changes increase the minor number (1.1), content changes the major number (2.0).

- Every change is described in the document control table with date, author role and summary.

- Superseded versions are marked “Superseded”, removed from the intranet and retained in the DMS archive.

- Urgent changes (for example a new legal requirement) may be approved by the AIGB chair and confirmed at the next AIGB meeting.

## 6.5  Distribution and access

Approved AIMS documents are published on the AIMS intranet page and are available to all staff (classification CBS Internal). Access to records follows need-to-know: impact assessments and risk registers may contain sensitive information about vulnerabilities and are restricted to the AIGB, the AIMS second line, Internal Audit and the relevant AI System Owner. Records containing confidential microdata are never stored outside the secure processing environment. External parties (auditors, supervisors) receive documents on request through the AIMS Manager.

## 6.6  Storage, preservation and protection

All AIMS documents and records are stored in the CBS document management system (DMS) [confirm system] or in designated system repositories (code repository, model registry, LLM gateway logs). Storage locations are backed up and protected in line with BIO2. Integrity of key records (approved impact assessments, AIGB decisions, audit reports) is protected by read-only status after approval. Logs needed to reconstruct AI incidents are protected against alteration and kept for the period in the annex.

## 6.7  Retention and disposal

Retention follows the CBS selection list under the Archives Act. From 1 January 2027 the Archives Act 2026 applies: records selected for permanent retention must be transferred to an archive repository after 10 years [verify CBS arrangements and transitional rules]. Until the selection list explicitly covers AIMS records, the proposed periods in the annex apply and are submitted to the records officer for confirmation. Personal data in records is not kept longer than needed (GDPR storage limitation). Destruction is approved by the records officer and logged; it is suspended for records subject to a Woo request, legal claim, audit or open incident.

## 6.8  External documents

The AIMS Manager keeps a list of external documents (ISO standards, EU AI Act and Commission guidelines, BIO2, Algorithm Register guidance, supplier documentation) with version and date. Changes are checked at least twice a year and assessed for impact through AIMS-12-01 Regulatory Crosswalk.

# 7  Records

- Master list of AIMS documents (ID, title, version, status, owner, next review) – AIMS Manager.

- List of external documents – AIMS Manager.

- Destruction log – records officer.

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-00-01 | AIMS Manual | Manual uses the annex list |
| AIMS-00-02 | Terms, Definitions and Abbreviations | Terms |
| AIMS-12-01 | Regulatory Crosswalk | External legal changes |
| AIMS-10-02 | Internal Audit Procedure and Programme | Audits check document control |

# Annex A – Documented information required by ISO/IEC 42001

The table lists documented information that ISO/IEC 42001 explicitly requires, and documented information CBS has decided is needed for Annex A controls. Retention periods are proposals pending confirmation against the CBS selection list. “Permanent” means selected for permanent retention and transfer under the Archives Act.

| Clause / control | Documented information | CBS document or record | Owner | Retention (proposed) |
|---|---|---|---|---|
| 4.3 | Scope of the AIMS | AIMS-01-03 | AIMS Manager | Permanent |
| 5.2; A.2.2 | AI policy | AIMS-02-01 | DG | Permanent |
| 5.3; A.3.2 | Roles, responsibilities and authorities | AIMS-02-02 | AIMS Manager | Superseded + 10 years |
| 6.1.2 | AI risk assessment process | AIMS-03-01 | AI Risk and Ethics Officer | Superseded + 10 years |
| 6.1.3 | AI risk treatment process; Statement of Applicability | AIMS-03-01; AIMS-03-03 | AI Risk and Ethics Officer; AIMS Manager | Superseded + 10 years |
| 6.1.4; A.5.2–A.5.5 | Impact assessment process and results | AIMS-03-04; completed AIMS-03-05 per system | AI Risk and Ethics Officer; AI System Owner | Results: permanent |
| 6.2 | AI objectives | AIMS-03-06 | AIMS Manager | 10 years |
| 7.1; A.4.2–A.4.6 | Resources for AI systems | AIMS-04-01 RDR per system | AI System Owner | Life of system + 7 years |
| 7.2 | Evidence of competence | AIMS-04-02 records (LMS, certificates) | HR / L&D | Employment + 2 years |
| 7.5.1 b | Documented information determined necessary by CBS | This annex; master list | AIMS Manager | Superseded + 10 years |
| 8.1; A.6.1.2–A.6.2.5 | Lifecycle planning, requirements, design, V&V, deployment records | AIMS-05-01 to AIMS-05-04 records; AIMS-05-02 completed | AI System Owner | Life of system + 7 years |
| 8.2; 8.3 | Results of AI risk assessment and treatment | AIMS-03-02 | AI Risk and Ethics Officer | 10 years per version |
| 8.4 | Results of AI system impact assessments | Completed AIMS-03-05 | AI System Owner | Permanent |
| A.6.2.6; A.6.2.8 | Operation, monitoring and event logs | AIMS-05-05 records; system logs | AI System Owner | Logs [1–3 years]; incidents 10 years |
| A.6.2.7 | Technical documentation | AIMS-05-02; AIMS-05-06 | AI Development Team | Life of system + 7 years |
| A.7.2–A.7.6 | Data for AI (acquisition, quality, provenance, preparation) | AIMS-06-01; AIMS-06-02 records | AI System Owner | Life of system + 7 years |
| A.8.2; A.8.5 | User documentation; information for interested parties; Algorithm Register entries | AIMS-07-01 records | AI System Owner | Life of system + 10 years |
| A.8.3; A.8.4 | External reports and incident communications | AIMS-07-02 records | Communications; DPO | 10 years |
| A.9.2–A.9.4 | Responsible use and oversight records (thresholds, overrides) | AIMS-08-01 acknowledgements; AIMS-08-02 records | AI System Owner | 7 years |
| A.10.2–A.10.4 | Supplier and customer records | AIMS-09-01; AIMS-09-02 | Procurement | Contract end + 7 years |
| 9.1 | Monitoring and measurement results | AIMS-10-01 reports | AIMS Manager | 10 years |
| 9.2.2 | Audit programme and audit results | AIMS-10-02 | Internal Audit function | 10 years |
| 9.3.3 | Results of management reviews | AIMS-10-03 minutes | AIMS Manager | Permanent |
| 10.2 | Nonconformities, actions taken and results of corrective action | AIMS-11-01 records | AIMS Manager | 10 years |
| 10.1 | Continual improvement (CBS choice) | AIMS-11-02 | AIMS Manager | 10 years |
