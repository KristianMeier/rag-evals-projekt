Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

Continual Improvement Register

| Document ID | AIMS-11-02 |
|---|---|
| Title | Continual Improvement Register |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clause 10.1 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose and scope

CBS continually improves how suitable, adequate and effective its AIMS is. This register collects improvement ideas for the AIMS and the AI systems AI-001 to AI-006, prioritises them and tracks them to completion. Nonconformities are handled in AIMS-11-01 Nonconformity and Corrective Action Procedure; observations and lessons from that process are entered here.

# 2  References and roles

ISO/IEC 42001:2023 clause 10.1. The AIMS Manager maintains the register and proposes priorities; improvement owners (often AI System Owners) deliver; the AIGB confirms priorities and resources in management review (AIMS-10-03 Management Review Procedure).

# 3  Process

## 3.1  Collecting improvements

Sources: audit observations (AIMS-10-02 Internal Audit Procedure and Programme), monitoring and KPI trends (AIMS-10-01 AIMS Monitoring and KPI Framework), incident and NC lessons, staff suggestions and concerns, feedback from users of statistics and AI-005, training evaluations (AIMS-04-02 AI Competence and Literacy Programme), regulatory and technical developments (AIMS-12-01 Regulatory Crosswalk), and peer learning in the European Statistical System.

## 3.2  Prioritising

Each item is scored on Benefit (1 low – 3 high: contribution to AIMS objectives, risk reduction, statistical quality or public trust) and Effort (1 high – 3 low). Priority = Benefit × Effort (1–9): 6–9 high, 3–4 medium, 1–2 low. Items linked to a legal deadline or a High risk are always high priority. The AIMS Manager reviews the register monthly; the AIGB confirms the top priorities quarterly.

## 3.3  Register fields and status

ID (CI-nn); date; source; description; AI system or AIMS area; benefit, effort, priority; owner (role); target date; status (Proposed, Approved, In progress, Done, Rejected); result and evidence. Done items stay in the register for [10 years] (AIMS-04-04 Control of Documented Information).

# 4  Initial register entries

| ID | Source | Improvement | Ben. | Eff. | Prio | Owner / target / status |
|---|---|---|---|---|---|---|
| CI-01 | AIMS build (AIMS-04-02) | Embed Tier 0 AI literacy e-learning in the onboarding workflow and block AI-004 access until Tier 1 is recorded. | 3 | 2 | 6 | AIMS Manager; Q2 2027; Approved |
| CI-02 | AI-004 pilot evaluation | Extend LLM gateway filters to detect patterns of confidential microdata (respondent IDs, BSN, business registration numbers) and block them. | 3 | 2 | 6 | CISO; Q2 2027; Proposed |
| CI-03 | Resource review (AIMS-04-01) | Implement experiment tracking and a model registry for AI-001 to AI-003 so every production model is traceable to its data and validation. | 3 | 1 | 3 | AI Development Team; Q4 2027; Proposed |
| CI-04 | Oversight design (AIMS-08-02) | Automate an override and agreement dashboard for AI-001 and AI-003 with alert thresholds. | 3 | 2 | 6 | AI System Owner AI-001; Q3 2027; Proposed |
| CI-05 | Transparency (AIMS-07-01) | Publish AI-001 to AI-003 in the Algorithm Register with English summaries and link them from methodological descriptions. | 3 | 3 | 9 | Communications; Q1 2027; Approved |
| CI-06 | Incident alignment (AIMS-07-02, AIMS-05-05) | Harmonise incident categories and severity mapping across the AIMS, security and privacy breach processes; one intake form. | 2 | 2 | 4 | AIMS Manager with CISO and DPO; Q3 2027; Proposed |
| CI-07 | Sustainability (AIMS-04-01) | Measure GPU hours and energy for AI-006 training runs and report per experiment. | 2 | 3 | 6 | AI System Owner AI-006; Q2 2027; Proposed |
| CI-08 | AI-005 preparation | Develop a reviewer playbook with examples of good, borderline and unacceptable answers for AI-005 before launch. | 3 | 3 | 9 | Communications; before go-live; Proposed |

# 5  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-11-01 | Nonconformity and Corrective Action Procedure | Corrective actions and observations |
| AIMS-10-03 | Management Review Procedure | Priorities confirmed |
| AIMS-03-06 | AI Objectives and Change Planning | Objectives improved |
| AIMS-10-01 | AIMS Monitoring and KPI Framework | Trends as input |
