Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

Human Oversight Procedure

| Document ID | AIMS-08-02 |
|---|---|
| Title | Human Oversight Procedure |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.9.2–A.9.4 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This procedure defines how people oversee CBS AI systems so that each system is used only for its intended purpose and its output is reliable enough for official statistics or public information. It sets the oversight model per use case, who may override or stop a system, what overseers must know, how automation bias is countered and how override rates are monitored.

# 2  Scope

All AI systems in AIMS-05-06 AI System Inventory (AI-001 to AI-006) in pilot or production. Experimental systems follow the research rules in section 6.2. Oversight requirements are designed per system in AIMS-05-02 AI Requirements and Design Template and verified before release in AIMS-05-04 AI Deployment and Release Procedure.

# 3  References

- ISO/IEC 42001 Annex A.9.2 (processes for responsible use), A.9.3 (objectives for responsible use), A.9.4 (intended use of the AI system).

- EU AI Act Art. 14 and 26 (human oversight for high-risk systems) – not legally applicable to CBS systems as currently classified, but used as good practice.

- European Statistics Code of Practice – sound methodology, accuracy and reliability.

# 4  Terms

- Human-in-the-loop – a person confirms or completes each output before it is used.

- Human-on-the-loop – the system acts automatically within limits; people monitor, sample and can intervene.

- Human-in-command – people decide whether and how the system is used and can stop it.

- Override – a person replaces or rejects an AI output. Automation bias – the tendency to accept automated output without enough scrutiny.

- Other terms: see AIMS-00-02 Terms, Definitions and Abbreviations.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Accountable for the oversight design and its operation; approves thresholds; decides on suspension. |
| Overseers (coders, analysts, reviewers, users) | Check output as instructed; override when needed; record overrides; escalate problems. |
| Head of Methodology | Sets and validates thresholds and sample sizes for AI-001 to AI-003; reviews override analysis. |
| AI Development Team | Builds oversight functions (confidence display, override logging, stop switch); produces monitoring reports. |
| AIGB chair | May order any AI system to be stopped. |

# 6  Procedure

## 6.1  Intended use and objectives

Each system’s intended purpose, users, conditions of use and not-allowed uses are recorded in its requirements (AIMS-05-02 AI Requirements and Design Template) and user documentation (AIMS-07-01 AI Transparency Procedure). Using a system outside its intended purpose requires a change through AIMS-05-01 AI System Lifecycle Procedure. Objectives for responsible use – for example a maximum error rate in automatically coded answers – are set per system and monitored as described below.

## 6.2  Oversight model per use case

| System | Model | Oversight mechanism | Overseers and frequency |
|---|---|---|---|
| AI-001 | On-the-loop with in-the-loop below threshold | Answers with model confidence at or above the threshold (initially [0.90], set per code level) are coded automatically; answers below go to manual coding. A blind random sample of [2 %] of automatic codes is coded manually without showing the model suggestion, to measure agreement. Thresholds are reviewed after each retraining. | Expert coders daily; methodologist reviews agreement per wave |
| AI-002 | On-the-loop | Imputed and edited values are flagged. Analysts review records with large influence on aggregates and run macro-editing checks on totals and distributions before release. Model output never overwrites values reported by respondents without a flag. | Statistical analysts per production run |
| AI-003 | On-the-loop with in-the-loop for exceptions | Products classified below the confidence threshold, new products and products with high expenditure weight are reviewed by price analysts before inclusion in the index. Monthly sample check of automatic classifications. | Price analysts monthly |
| AI-004 | In-the-loop (user) | The user is the overseer: output is a draft that the user checks and owns (AIMS-08-01). Gateway filters and logging support oversight. | Each user; gateway administrators weekly |
| AI-005 | On-the-loop with strong guardrails | Before launch: answer quality tested on a reviewed question set. In operation: answers restricted to published CBS content with source links; questions on unpublished figures, individuals or opinions are refused; daily review of a sample of [n] answers and all answers flagged by users; automatic alerts on spikes in negative feedback. | Answer reviewers daily; Communications weekly |
| AI-006 | In-command (research) | All outputs reviewed by researchers; no output is used in published statistics. Moving to production requires a new oversight design. | Researchers per experiment |

## 6.3  Authority to override and to stop

| Action | Who and how |
|---|---|
| Override a single output | Any trained overseer, at any time, without approval. The override and a reason code are recorded in the system. |
| Pause automatic processing (e.g. send all AI-001 answers to manual coding) | AI System Owner, or the team lead on duty if the AI System Owner is not reachable and quality is at risk. Fallback process starts immediately. |
| Suspend or stop a system | AI System Owner; AIGB chair; CISO for security reasons. AI-005 has a technical stop switch that replaces the chat with a notice; AI-004 access can be closed in the gateway. |
| Restart after suspension | AI System Owner, after cause analysis and, for S1/S2 incidents, agreement of the AIGB chair. |

Every overseer may and must escalate when they believe output is systematically wrong, even if each individual case looks small. Nobody is blamed for a justified stop. Suspensions are handled as incidents under AIMS-05-05 AI Operation, Monitoring and Incident Procedure.

## 6.4  Competence of overseers

Overseers complete Tier 1 and the system-specific oversight module in AIMS-04-02 AI Competence and Literacy Programme before they start. They must understand what the system is designed to do, its known weaknesses, how to read confidence scores and flags, and how to override, escalate and stop. Coders and reviewers take part in calibration sessions at least [twice a year], where they code or judge the same cases and discuss differences.

## 6.5  Countering automation bias

- Blind samples: quality samples are judged without showing the model suggestion (AI-001, AI-003).

- Show uncertainty: confidence scores and flags are visible to overseers; low-confidence items are visually marked.

- Manageable workload: review volumes per person per day are limited [set per system] so that reviews remain real.

- Seeded checks: test cases with known correct answers are inserted periodically to check that reviewers detect errors.

- Rotation and feedback: reviewers rotate between tasks and receive feedback on their agreement rates.

- Culture: managers stress that overriding the system is a normal and valued part of the job.

## 6.6  Monitoring of oversight

The AI Development Team produces oversight indicators as part of the monitoring in AIMS-05-05 AI Operation, Monitoring and Incident Procedure; key indicators are included in AIMS-10-01 AIMS Monitoring and KPI Framework. Values outside the bands below trigger an investigation by the AI System Owner and the Head of Methodology.

| Indicator | Systems | Trigger for investigation |
|---|---|---|
| Share of items processed automatically | AI-001, AI-003 | Change of more than [10 percentage points] between periods |
| Agreement between automatic and blind manual coding | AI-001, AI-003 | Below [target, e.g. 90 %] at the published level of detail |
| Override rate by overseers | AI-001 to AI-003 | Sudden rise (possible model drift) or near zero (possible automation bias) |
| Imputation share per variable | AI-002 | Above [x %] or large change from previous run |
| Negative feedback and refused-answer rate | AI-005 | Above [x %] of answers per day |
| Review backlog | AI-001, AI-005 | Not cleared within [2 working days] |
| Seeded-check detection rate | AI-001, AI-005 | Below [90 %] |

# 7  Records

- Oversight design and threshold decisions with justification – AI System Owner / Head of Methodology.

- Override logs with reason codes; blind-sample results; calibration results – AI Development Team.

- Suspension and restart decisions – AI System Owner. Retention per AIMS-04-04 Control of Documented Information.

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-05-02 | AI Requirements and Design Template | Oversight requirements in design |
| AIMS-05-05 | AI Operation, Monitoring and Incident Procedure | Monitoring and incidents |
| AIMS-04-02 | AI Competence and Literacy Programme | Overseer competence |
| AIMS-07-01 | AI Transparency Procedure | Users informed about oversight |
| AIMS-08-01 | AI Acceptable Use Policy | User duties for AI-004 |
| AIMS-10-01 | AIMS Monitoring and KPI Framework | Oversight indicators |
