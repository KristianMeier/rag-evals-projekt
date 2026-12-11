Statistics Netherlands (CBS) – AI Management System (ISO/IEC 42001:2023)

AIMS Monitoring and KPI Framework

| Document ID | AIMS-10-01 |
|---|---|
| Title | AIMS Monitoring and KPI Framework |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 2026-12-10 |
| ISO/IEC 42001 reference | Clause 9.1 (monitoring, measurement, analysis and evaluation); supports clauses 6.2 and 9.3 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 2026-12-10 | AIMS Manager | First draft prepared in Session 5 (integration session) of the AIMS documentation project. |

# Purpose

This framework defines how CBS monitors, measures, analyses and evaluates the performance and effectiveness of its AI Management System (AIMS) and of the AI systems within its scope. It specifies what is measured, the methods used, when measurement takes place, who is responsible, and when results are analysed and reported. It is the main source of evidence for management review (AIMS-10-03 Management Review Procedure) and for measuring progress on the AI objectives in AIMS-03-06 AI Objectives and Change Planning.

# Scope

The framework covers (a) the performance of the AIMS processes P01–P14 defined in AIMS-00-01 AIMS Manual and (b) the performance of AI systems AI-001 to AI-006 in so far as they are in Pilot or Production. Experimental systems (currently AI-006) are monitored through the experimentation records and enter the KPI set when they progress to Pilot.

# References

- ISO/IEC 42001:2023, clause 9.1; clause 6.2 (measurable objectives); Annex A controls A.6.2.6 and A.9.3.

- ISO/IEC 27004 (monitoring and measurement principles, used by analogy).

- European Statistics Code of Practice, principle 4 (commitment to quality) and principle 12 (accuracy and reliability).

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. A KPI is a measure with a defined formula, target and owner. A threshold is a value that triggers action (amber or red). Drift is a change in input data or in the relation between inputs and outcomes that may reduce model performance.

# Roles and responsibilities

| Role | Responsibility |
|---|---|
| AIMS Manager | Owns the framework; consolidates KPI data; produces the quarterly AIMS performance report; proposes new or changed KPIs. |
| KPI owners (table 2) | Collect data according to the method, check data quality, explain deviations and propose actions. |
| AI System Owner | Ensures system-level monitoring (accuracy, drift, overrides) is implemented through AIMS-05-05 AI Operation, Monitoring and Incident Procedure. |
| AI Risk and Ethics Officer | Reviews whether KPI results change risk ratings; challenges targets. |
| Head of Methodology | Approves measurement methods for statistical accuracy KPIs (KPI-06 to KPI-08, KPI-11). |
| AIGB | Reviews the quarterly report; decides on actions for red KPIs; approves the KPI set annually. |
| Internal Audit function | Tests the reliability of a sample of KPIs during audits. |

# Monitoring and measurement

## What is monitored and measured

Table 1 – Monitoring areas

| Area | What is monitored | Method |
|---|---|---|
| AIMS conformity and effectiveness | Coverage of impact and risk assessments; treatment progress; corrective actions; audit delivery | Register extracts; internal audit |
| Competence and awareness | Completion of literacy and role-based training; awareness survey results | HR learning platform; annual survey |
| AI system performance | Accuracy, bias across subgroups, drift, latency and availability | Automated MLOps monitoring; quality samples; evaluation sets |
| Human oversight | Override rates; reviewer workload; escalations | Oversight logs (AIMS-08-02) |
| Transparency and external obligations | Algorithm Register entries; Art. 50 disclosures; requests and complaints | Register check; complaint log |
| Incidents and concerns | Number, severity, handling time; concerns reported | Incident log; concern reporting log (AIMS-02-04) |
| Suppliers | Supplier performance, notified model changes, service incidents for AI-004 / AI-005 | Supplier reviews (AIMS-09-01) |
| Context | Regulatory change (AI Act, Digital Omnibus, national implementation), technology change | Horizon scanning by AIMS Manager |

## Methods and validity

Measurement methods must produce comparable and reproducible results. For statistical accuracy KPIs, CBS uses random or stratified quality samples coded or checked by experts who did not see the AI output, with sample sizes set by the Head of Methodology so that the confidence interval of the measured accuracy is no wider than ±[x] percentage points. Accuracy is also reported for relevant subgroups (for example region, sector, survey mode) to detect unequal performance. For generative AI (AI-004, AI-005) CBS maintains versioned evaluation sets with reference answers, refreshed at least quarterly, and uses a reviewer panel; automated metrics are used only as a supplement.

## AI objectives and KPI linkage

Each KPI supports one AI objective. The objectives below are provisional [align with Session 2 output – AIMS-03-06].

| Objective | Description |
|---|---|
| OBJ-01 | Every AI system in scope is registered in the inventory and has a valid, approved impact assessment before production use. |
| OBJ-02 | Staff working with AI are competent: role-based training for AI roles and basic AI literacy for all staff. |
| OBJ-03 | AI systems used in statistical production meet documented accuracy and quality thresholds and are monitored for drift. |
| OBJ-04 | CBS is transparent about its AI use: Algorithm Register entries and AI Act Art. 50 disclosures are complete and current. |
| OBJ-05 | Incidents, concerns and nonconformities are handled promptly and lead to lasting improvement. |
| OBJ-06 | The AIMS is effective and ready for accredited ISO/IEC 42001 certification. |

## KPI set

Table 2 – AIMS and AI system KPIs

| ID | KPI | Definition / formula | Target | Frequency | Data source | Owner (role) | Objective |
|---|---|---|---|---|---|---|---|
| KPI-01 | Impact assessment coverage | % of AI systems in Production or Pilot with a valid, AIGB-approved impact assessment (not older than the review interval) | 100 % | Quarterly | AIMS-05-06 inventory; AIMS-03-05 records | AI Risk and Ethics Officer | OBJ-01 |
| KPI-02 | Inventory completeness | % of AI systems found by the annual AI discovery scan (procurement, IT asset and project data) that were already registered | ≥ 95 % | Annually | Discovery scan; AIMS-05-06 | AIMS Manager | OBJ-01 |
| KPI-03 | Risk treatment on schedule | % of risk treatment actions completed by their due date | ≥ 85 % | Quarterly | AIMS-03-02 | AI Risk and Ethics Officer | OBJ-01 |
| KPI-04 | AI literacy – all staff | % of staff who completed the basic AI literacy module in the last 24 months | ≥ 90 % (Y1: 70 %) | Quarterly | HR learning platform | AIMS Manager | OBJ-02 |
| KPI-05 | Role-based AI competence | % of staff in AI roles (System Owners, Development Teams, methodologists, AIGB) meeting their competence profile | 100 % | Semi-annually | AIMS-04-02 records | AIMS Manager | OBJ-02 |
| KPI-06 | Coding accuracy AI-001 | Share of automatically coded answers whose ISCO / NACE code agrees with expert coding in the quarterly audit sample, at the level used for publication [align threshold with AIMS-05-03] | ≥ [x] % ISCO; ≥ [y] % NACE | Quarterly | Quality sample; AIMS-05-05 monitoring | AI System Owner (AI-001) | OBJ-03 |
| KPI-07 | Imputation quality AI-002 | Bias and RMSE of imputed values versus held-out observed values for key variables, compared with the validated baseline | Within validated tolerance | Per production cycle | Validation report; monitoring | AI System Owner (AI-002) | OBJ-03 |
| KPI-08 | Classification accuracy AI-003 | Precision of CPI product classification in the monthly check sample (by COICOP group, weighted by expenditure share) | ≥ [x] % | Monthly | CPI quality sample | AI System Owner (AI-003) | OBJ-03 |
| KPI-09 | Drift alerts resolved | Number of data or concept drift alerts raised, and % resolved (retrain, recalibrate or accept with rationale) within 20 working days | 100 % within 20 days | Monthly | MLOps monitoring | AI System Owner | OBJ-03 |
| KPI-10 | Human override rate | Share of AI outputs changed by human reviewers (AI-001 coding, AI-002 edits, AI-003 classes); tracked against an expected band | Within agreed band [set per system] | Monthly | Oversight records (AIMS-08-02) | AI System Owner | OBJ-03 |
| KPI-11 | LLM answer accuracy AI-005 | % of answers in a stratified monthly evaluation set judged correct and grounded in CBS sources (incl. correct citation of the StatLine table) | ≥ 95 % before launch; ≥ 97 % in operation | Monthly (pilot: weekly) | Evaluation set; reviewer panel | AI System Owner (AI-005) | OBJ-03 |
| KPI-12 | Transparency compliance | % of AI systems in scope with a current Algorithm Register entry and, for AI-004 / AI-005, the required Art. 50 disclosure in place | 100 % | Quarterly | Algorithm Register; AIMS-07-01 | Communications | OBJ-04 |
| KPI-13 | AI incidents | Number of AI incidents by severity S1–S4 and % of S1/S2 incidents with root cause analysis completed within 30 days | 0 S1; 100 % RCA | Monthly | AIMS-05-05 incident log | AIMS Manager | OBJ-05 |
| KPI-14 | Overdue corrective actions | Number and % of corrective actions past their due date | ≤ 10 %; none > 90 days | Monthly | AIMS-11-01 log | AIMS Manager | OBJ-05 |
| KPI-15 | Audit programme delivery | % of planned internal audits completed in the quarter, and number of open major findings | 100 %; 0 major open before stage 1 | Quarterly | AIMS-10-02 programme | Internal Audit function | OBJ-06 |

Targets in square brackets are set by the AI System Owner and the Head of Methodology on the basis of the validation report and approved by the AIGB. Thresholds: green – target met; amber – within 10 % of target or first deviation; red – more than 10 % from target, or amber for two consecutive periods. Red KPIs for AI system performance are treated as potential incidents under AIMS-05-05 AI Operation, Monitoring and Incident Procedure.

## When monitoring and measurement take place

System-level monitoring (drift, accuracy, overrides) runs continuously or per production cycle as defined per system in AIMS-05-05 AI Operation, Monitoring and Incident Procedure. KPI values are collected at the frequency in table 2 and consolidated by the AIMS Manager within 10 working days after the end of each quarter.

# Analysis, evaluation and reporting

Table 3 – Reporting cycle

| Report | Frequency | Content | Audience |
|---|---|---|---|
| System dashboard | Continuous / monthly | System KPIs, drift alerts, overrides, incidents | AI System Owner; AI Development Team |
| AIMS performance report | Quarterly | All KPIs with trend, RAG status, analysis of causes, proposed actions, risk impact | AIGB |
| Management review input | Annually (semi-annually in year 1) | Trends over 12 months, objective achievement, effectiveness evaluation | DG and Management Board |
| Transparency summary | Annually | Selected KPIs on AI use (e.g. accuracy of AI-005) for the annual report | Public; CCS |

Analysis covers trends over at least four periods, comparison with targets, subgroup differences and correlation with incidents or changes. The evaluation concludes whether each objective is on track and whether the AIMS is effective. Conclusions and actions are recorded in the AIGB minutes; actions are tracked in AIMS-11-02 Continual Improvement Register or, for nonconformities, in AIMS-11-01 Nonconformity and Corrective Action Procedure.

## Review of the KPI set

The AIMS Manager reviews the KPI set annually before the management review and when AI systems enter or leave the scope. KPIs that no longer support decisions are removed; new KPIs are added for new risks. Changes are approved by the AIGB.

# Records

- KPI data sets and calculation scripts (versioned).

- Quarterly AIMS performance reports and AIGB minutes.

- Quality samples and evaluation sets with reviewer judgements.

- Records are retained for at least one certification cycle (3 years) [verify against the CBS selection list].

# Related documents

- AIMS-03-06 AI Objectives and Change Planning

- AIMS-05-05 AI Operation, Monitoring and Incident Procedure

- AIMS-08-02 Human Oversight Procedure

- AIMS-10-02 Internal Audit Procedure and Programme

- AIMS-10-03 Management Review Procedure

- AIMS-11-01 Nonconformity and Corrective Action Procedure
