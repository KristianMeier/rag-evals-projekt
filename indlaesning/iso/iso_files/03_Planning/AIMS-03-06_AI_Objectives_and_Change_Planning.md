Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI Objectives and Change Planning

AIMS-03-06

| Field | Value |
|---|---|
| Document ID | AIMS-03-06 |
| Title | AI Objectives and Change Planning |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | CBS Management Board (on proposal of the AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clauses 6.2, 6.3; Annex A.6.1.2, A.9.3 (input) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose

This document sets the measurable AI objectives of Statistics Netherlands (CBS) and the plans to achieve them, and describes how changes to the AI management system (AIMS) are planned and controlled. It implements the ISO/IEC 42001 requirements on AI objectives and planning to achieve them, and on planning of changes. The objectives translate the commitments in the AI Policy (AIMS-02-01 AI Policy) and the Responsible AI Principles (AIMS-02-03 Responsible AI Principles) into targets against which the AIMS can be measured.

# 2  Scope

The objectives apply to the AIMS as a whole and to AI systems AI-001 to AI-006. The change planning section applies to changes in the AIMS itself (policies, processes, roles, scope, documents, tools). Changes to individual AI systems are controlled through AIMS-05-01 AI System Lifecycle Procedure and AIMS-05-04 AI Deployment and Release Procedure; if such a change affects the AIMS, it also follows section 6.3.

# 3  References

- ISO/IEC 42001:2023 clause 6.2 (AI objectives and planning to achieve them) and clause 6.3 (planning of changes); Annex A.6.1.2 and A.9.3 (objectives for responsible development and use, as input).

- European Statistics Code of Practice (quality and trust principles).

- Regulation (EU) 2024/1689 Art. 4 and Art. 50, as amended by Regulation (EU) 2026/1744.

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. An AI objective is a result to be achieved by the AIMS, set at relevant functions and levels, measurable where practicable.

# 5  Roles and responsibilities

- CBS Management Board approves the AI objectives on proposal of the AIGB and reviews them in management review (AIMS-10-03 Management Review Procedure).

- AIGB proposes objectives, monitors progress quarterly and approves significant AIMS changes.

- AIMS Manager maintains this document, coordinates planning, reports progress, and manages the AIMS change process.

- Objective owners (named per objective) plan actions, secure resources and report results.

- AI Risk and Ethics Officer ensures objectives reflect the risk profile in AIMS-03-02 AI Risk Register and Treatment Plan.

# 6  AI objectives and change planning

## 6.1  How the objectives were set

The objectives are derived from three sources: the commitments of the AI Policy and the Responsible AI Principles, the highest risks and the opportunities in AIMS-03-02 AI Risk Register and Treatment Plan, and requirements of interested parties in AIMS-01-02 Interested Parties Register (notably the AI Act, the CCS and users of statistics). Each objective is consistent with the AI Policy, measurable, monitored, communicated through AIMS-04-03 AIMS Communication Plan and updated when circumstances change. KPIs are included in AIMS-10-01 AIMS Monitoring and KPI Framework.

## 6.2  AI objectives

Deadlines are relative to the start of AIMS implementation (year 1 = first year after approval of the AI Policy).

| ID | Objective | KPI | Target | Owner | Deadline | Resources | How evaluated | Principle(s) supported |
|---|---|---|---|---|---|---|---|---|
| OBJ-01 | Full visibility of AI use: every AI system in scope is registered, classified and owned. | Share of known AI systems recorded in AIMS-05-06 with AI System Owner and confirmed AI Act classification | 100 % | AIMS Manager | Q2 year 1; then continuous | AI discovery survey (TA-01) | Quarterly inventory reconciliation; internal audit sample | Accountability; transparency |
| OBJ-02 | Every AI system is assessed for its impact before use and kept up to date. | Share of production and pilot AI systems with an AIGB-approved, in-date integrated impact assessment | 100 % (AI-001–AI-004 by Q3 year 1; AI-005 before go-live) | AI Risk and Ethics Officer | Q3 year 1 | 15 days per system (TA-06) | Quarterly report to AIGB from AIMS-03-04 records | Human-centred; fairness |
| OBJ-03 | Staff working with AI are AI-literate for their role. | Completion rate of role-based training: (a) AI-004 users; (b) AI System Owners, AI Development Team and reviewers | (a) ≥ 95 %; (b) 100 % | AIMS Manager | Q4 year 1 | Training budget [€ x] (TA-03) | Learning platform reports; AIMS-04-02 | Competence; responsible use |
| OBJ-04 | AI used in statistical production is at least as accurate as the method it replaces and does not create bias between groups. | Systems AI-001 to AI-003 meeting accuracy thresholds set in their V&V plans; maximum accuracy gap between monitored subgroups | 100 % of systems meet thresholds; subgroup gap ≤ [5] percentage points; 0 corrections of published figures caused by AI errors | AI System Owners (AI-001–AI-003) | Each quarter from Q2 year 1 | Monitoring dashboards (TA-08, TA-12) | Quarterly quality reports; validation by Head of Methodology | Accuracy; fairness; reliability |
| OBJ-05 | AI never compromises statistical confidentiality. | Number of confirmed confidentiality breaches involving AI systems; share of AI suppliers handling CBS data with no-training and EU processing clauses | 0 breaches; 100 % of contracts | CISO (with DPO) | Continuous; contracts by Q2 year 1 | DLP configuration; contract renegotiation (TA-14) | Incident register (AIMS-05-05); contract review | Confidentiality; security |
| OBJ-06 | CBS is transparent about its use of AI. | Share of in-scope AI systems with public impact published in the Dutch Algorithm Register; Art. 50 disclosures in place for AI-004 and AI-005 | 100 % | AIMS Manager (with Communications) | Q4 year 1 (AI-005: at go-live) | 5 days per entry | Register check; review of user interfaces | Transparency; public trust |
| OBJ-07 | AI risks are treated on time. | Share of treatment actions completed by due date; age of open Critical risks | ≥ 90 % on time; no Critical risk open > 3 months | AI Risk and Ethics Officer | Quarterly from Q2 year 1 | Within existing roles | Quarterly risk report to AIGB (AIMS-03-02) | Accountability; robustness |
| OBJ-08 | AI suppliers meet CBS requirements. | Share of AI suppliers assessed with AIMS-09-02 before contract and reviewed annually | 100 % | Procurement | Q3 year 1 | Procurement 0.2 FTE | Supplier file review; internal audit | Accountability across value chain |

## 6.3  Planning to achieve the objectives

For each objective the owner records in the AIMS action list: what will be done, the resources required, who is responsible, when it will be completed and how results will be evaluated. Many actions are shared with the risk treatment plan in AIMS-03-02 AI Risk Register and Treatment Plan (references TA-xx in the table). Progress is reported:

- quarterly to the AIGB, using a traffic-light status per objective (on track, at risk, off track) with corrective measures for objectives at risk;

- annually in management review, where the objectives for the next year are confirmed or revised;

- through the KPI dashboard defined in AIMS-10-01 AIMS Monitoring and KPI Framework.

An objective that is off track for two consecutive quarters is treated as a potential nonconformity under AIMS-11-01 Nonconformity and Corrective Action Procedure.

## 6.4  Planning of changes to the AIMS

When CBS determines the need to change the AIMS, the change is carried out in a planned way. Typical changes are: extension of the scope (e.g. a new AI use case category or a new location such as Bonaire), changes in roles or governance bodies, new or revised policies and procedures, changes required by new legislation (e.g. AI Act guidance), changes after audits, incidents or management review, and changes in supporting tools.

### 6.4.1  Change process

- Request – anyone may propose a change; the requester completes the change request form (section 6.4) and sends it to the AIMS Manager.

- Assess – the AIMS Manager, with the AI Risk and Ethics Officer, assesses the purpose of the change and its potential consequences: effect on the integrity of the AIMS, on AI risks and impact assessments, on the Statement of Applicability, on other management systems (BIO2 ISMS, privacy, quality), and on interested parties.

- Plan – the AIMS Manager determines the resources needed, the allocation of responsibilities, the timeline and the documents to update.

- Approve – minor changes (editorial or within one procedure without effect on roles or risk) are approved by the AIMS Manager. Significant changes (scope, policy, roles, risk criteria, SoA) are approved by the AIGB; changes to the AI Policy or the risk appetite are approved by the DG.

- Implement and communicate – documents are updated under AIMS-04-04 Control of Documented Information; affected staff are informed under AIMS-04-03 AIMS Communication Plan.

- Review – the AIMS Manager verifies that the change achieved its purpose and records the result; lessons go to AIMS-11-02 Continual Improvement Register.

## 6.5  Change request form

| Field | Entry |
|---|---|
| Change request ID | CR-[year]-[nnn] |
| Requester (role) and date |  |
| Description of the change |  |
| Purpose and reason (e.g. legal change, audit finding, improvement) |  |
| Potential consequences | AIMS integrity:  AI risks / impact assessments (risk IDs):  Statement of Applicability:  Other management systems (ISMS, privacy, quality):  Interested parties: |
| Documents affected (AIMS IDs) |  |
| Resources required (FTE, budget, tools) |  |
| Responsibilities (who implements, who communicates) |  |
| Planned timeline |  |
| Classification | ☐ Minor (AIMS Manager)   ☐ Significant (AIGB)   ☐ Policy / risk appetite (DG) |
| Decision, date and approver (role) | ☐ Approved   ☐ Approved with conditions   ☐ Rejected |
| Post-implementation review (date, result) |  |

# 7  Records

Approved objectives, quarterly progress reports, change requests and decisions are retained as AIMS records under AIMS-04-04 Control of Documented Information for the life of the AIMS plus [7] years [verify with CBS selection list].

# 8  Related documents

AIMS-02-01 AI Policy; AIMS-02-03 Responsible AI Principles; AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-04-02 AI Competence and Literacy Programme; AIMS-04-03 AIMS Communication Plan; AIMS-04-04 Control of Documented Information; AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-06 AI System Inventory; AIMS-09-02 AI Procurement Requirements Checklist; AIMS-10-01 AIMS Monitoring and KPI Framework; AIMS-10-03 Management Review Procedure; AIMS-11-01 Nonconformity and Corrective Action Procedure; AIMS-11-02 Continual Improvement Register.

## Open items

- Target for the subgroup accuracy gap (OBJ-04) to be calibrated after the first V&V results.

- Budget [€ x] for training to be confirmed.

- Alignment of the objective wording with the final versions of AIMS-02-01 and AIMS-02-03 to be checked.
