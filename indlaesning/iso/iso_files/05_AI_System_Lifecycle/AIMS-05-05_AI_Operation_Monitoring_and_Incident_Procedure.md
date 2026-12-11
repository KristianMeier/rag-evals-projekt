Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-05

AI Operation, Monitoring and Incident Procedure

| Title | AI Operation, Monitoring and Incident Procedure |
|---|---|
| Document ID | AIMS-05-05 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A controls A.6.2.6, A.6.2.8 (supports A.8.4 and clause 8.1) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose

This procedure defines how CBS operates and monitors AI systems in production, records event logs, and detects, handles and learns from AI incidents. It implements A.6.2.6 (AI system operation and monitoring) and A.6.2.8 (AI system recording of event logs) and contributes to A.8.4 (communication of incidents), for which external communication is handled in AIMS-07-02 AI Incident Communication and External Reporting.

# Scope

All AI systems in operation or pilot: AI-001, AI-002, AI-003 (production), AI-004 (pilot) and AI-005 (from go-live). AI-006 is experimental and is not monitored under this procedure until it transfers to the full route; incidents in experiments (for example a data handling error) are still reported under section 6.4.

# References

- ISO/IEC 42001:2023 A.6.2.6, A.6.2.8, A.8.4; clause 8.1; clause 10.2 via AIMS-11-01.

- GDPR Art. 33 and 34 (notification of personal data breaches to the Dutch Data Protection Authority (Autoriteit Persoonsgegevens) within 72 hours of becoming aware, and to data subjects where the risk is high).

- BIO2 (version 1.3, published in Staatscourant 2026, 7416) and the CBS security incident process; Cyberbeveiligingswet obligations where applicable [verify status and applicability to CBS].

- EU AI Act: serious-incident reporting (Art. 73) applies only to providers of high-risk systems; not currently applicable because no CBS system is classified high-risk (Annex III obligations apply from 2 December 2027).

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. An AI incident is an event in which an AI system, through its outputs, behaviour or data handling, causes or could plausibly cause harm on one of the five impact dimensions: individuals and fundamental rights; statistical quality and public trust; confidentiality and security; legal and regulatory; operational. A near miss is an AI incident stopped before harm occurred (for example a wrong coding batch detected before publication). A threshold breach is a monitoring value outside its defined limit; not every breach is an incident.

# Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Accountable for operation; receives monitoring reports; leads incident response for their system; decides on rollback and suspension (S3/S4) and proposes for S1/S2. |
| AI Development Team | Operates monitoring, investigates breaches, implements fixes and rollbacks, maintains logs. |
| AIMS Manager | Maintains the AI incident register, coordinates S1/S2 incidents, reports monitoring and incident KPIs (AIMS-10-01), ensures post-incident reviews and corrective actions (AIMS-11-01). |
| Head of Methodology | Assesses impact on published statistics; decides on corrections and revisions with the AI System Owner. |
| CISO | Leads incidents with a security component through the CBS security incident process. |
| DPO / FG | Assesses personal data breaches and advises on notification under GDPR Art. 33/34. |
| AIGB (chair) | Informed of S1/S2 incidents; decides on suspension of a system for S1; approves closure of S1 incidents. |
| Communications | External communication via AIMS-07-02. |
| Users and overseers | Report anomalies and overrides; staff may also use AIMS-02-04 AI Concern Reporting Procedure. |

# Procedure

## Operation

Each system has an operating manual (part of AIMS-05-02 Part G) describing production schedules, inputs, outputs, dependencies, human oversight steps, fallback method and contacts. Operation follows the instructions for use; any use outside the intended purpose is not allowed (AIMS-08-01 AI Acceptable Use Policy). Access to production models and configurations is limited to authorised members of the AI Development Team.

## Monitoring metrics and thresholds per use case

Metrics are calculated per production cycle (or weekly for AI-004 and AI-005). Thresholds are initial values, set from drift baselines in the validation report (AIMS-05-03) and to be recalibrated after six months. Amber triggers investigation by the AI Development Team within [5] working days; red triggers immediate review by the AI System Owner and an incident assessment (section 6.4).

Table 1 – Monitoring metrics and initial thresholds [to be calibrated]

| ID | Metric | Amber | Red | Data / frequency |
|---|---|---|---|---|
| AI-001 | Precision of auto-coded records | < [95]% | < [92]% or any major group < [85]% | Monthly audit sample of [500] records |
|  | Auto-coding rate | ± [10] pp vs. baseline | ± [20] pp | Per batch |
|  | Calibration error (ECE) | > [0.03] | > [0.06] | Monthly |
|  | Input drift (PSI on answer length and vocabulary); predicted-class distribution | PSI > [0.1] | PSI > [0.25] | Per batch |
|  | Coder override rate | > [1.5] × baseline | > [2] × baseline | Per batch |
| AI-002 | Share of records imputed | ± [5] pp vs. baseline | ± [10] pp | Per production cycle |
|  | Relative difference of key aggregates vs. reference method (control sample) | > [0.5]% | > [1]% | Per production cycle |
|  | Distribution distance (KS) imputed vs. observed | > baseline + [0.05] | > baseline + [0.1] | Per production cycle |
|  | Analyst override rate | > [1.5] × baseline | > [2] × baseline | Per production cycle |
| AI-003 | Precision on monthly labelled sample | < [95]% | < [90]% | Monthly, before CPI compilation |
|  | Expenditure-weighted misclassification | > [2]% | > [4]% | Monthly |
|  | Share of products with low confidence | > [10]% | > [20]% | Monthly |
|  | Source website and feed changes | Structure change detected | Failure of a major retailer feed | Each scrape |
| AI-004 | Confidential-data detections (DLP) | ≥ 1 per week | Confidential data sent externally | Weekly |
|  | User-reported harmful or wrong output | > [5] per month | Any harmful output with external effect | Continuous |
|  | Use outside pilot user group; supplier model version | Any; unannounced change | Repeated; change outside contract | Weekly |
| AI-005 | Factual accuracy on evaluation set | < [98]% | < [95]% | Weekly |
|  | Hallucination rate | > [2]% | > [5]% | Weekly |
|  | Answers with StatLine source link | < [100]% | < [95]% | Weekly |
|  | Prompt-injection or abuse detections | Spike > [3] × baseline | Any successful attack | Continuous |
|  | Negative user feedback rate | > [10]% | > [20]% | Continuous |

Override statistics are produced together with AIMS-08-02 Human Oversight Procedure: a sharp rise may signal model drift; a fall to zero may signal that overseers no longer check outputs (automation bias). Both directions are investigated.

### Drift detection and periodic performance review

- Data drift: input distributions are compared with the validation baseline using the population stability index (PSI) or comparable measures. Known causes (new questionnaire version, new retailer, seasonality) are documented.

- Concept drift: checked through labelled audit samples, because the relationship between input and correct output can change (e.g. new occupations, new product types).

- Monthly monitoring summary to the AI System Owner; quarterly performance review by the AI System Owner, Head of Methodology and AI Development Team; summary to the AIMS Manager for AIMS-10-01 AIMS Monitoring and KPI Framework and management review.

- Two consecutive amber periods or one red period trigger re-evaluation under AIMS-05-01 (stage 8).

### Human override statistics

Overrides are a key signal of model quality and of the effectiveness of human oversight. For each system with human review the following are reported monthly, in cooperation with AIMS-08-02:

| Statistic | Use |
|---|---|
| Override rate (overall and per class or subgroup) | Detects drift or weak classes; concentration in one class or subgroup indicates bias. |
| Share of reviewed records where reviewer confirmed the AI output | Very high confirmation combined with low audit precision indicates automation bias. |
| Override reasons (coded) | Distinguishes model errors from input problems or changed instructions. |
| Time spent per reviewed record | Supports resource planning and checks that review is real, not cursory. |
| Audit precision of reviewed vs. non-reviewed records | Tests whether the routing threshold is set correctly. |

### Monitoring report content

The monthly monitoring summary has a fixed structure: (1) status per metric (green/amber/red) with trend; (2) breaches and actions taken; (3) override statistics; (4) incidents and near misses; (5) changes released in the period; (6) open actions. The quarterly performance review adds a comparison with validation results, a review of thresholds and a recommendation to continue, adjust or re-evaluate.

### Suspension and restart

A system is suspended (automatic processing stopped and fallback used) when a red threshold cannot be explained and resolved before the next publication deadline, or when an S1 or S2 incident is open and the impact on outputs is not yet known. The AI System Owner decides on suspension, except for S1 incidents where the AIGB chair may decide. Restart requires: the cause identified and fixed; the fix tested according to its change class (AIMS-05-04); and, after an S1 or S2 incident, agreement of the Head of Methodology.

## Event logging

| Aspect | Requirement | Note |
|---|---|---|
| What is logged | Model and configuration version used per run or request Input record IDs (not content) and output, confidence score and routing decision Human overrides with reason code Threshold breaches and alerts Deployments, rollbacks, access to models and logs For AI-004/AI-005: timestamp, pseudonymised session ID, prompt and response, retrieved sources, guardrail actions | Logs must enable reconstruction of how a published figure or answer came about. |
| Retention | AI-001–AI-003 run logs: [5] years (supports revisions) AI-004 prompts and responses: [30] days, then deleted; aggregated metrics [2] years AI-005 prompts and responses: [90] days, pseudonymised; aggregates [2] years Security logs: per BIO2 policy | Proposed; confirm with DPO and records management. |
| Access | Read access limited to the AI Development Team for the system, validation team, CISO staff for security cases and DPO; access itself is logged. | Role-based, least privilege |
| Protection | Logs stored in CBS environment, integrity-protected (append-only or hashing), encrypted at rest; prompt logs scanned and personal data minimised. | BIO2 controls |

## AI incident management

### Severity levels

Severity follows the shared impact scale of AIMS-03-01 AI Risk Management Methodology. The highest impact on any of the five dimensions determines the level.

| Level | Impact | CBS examples | Response |
|---|---|---|---|
| S1 Critical | 5 Severe | Wrong figures published in a key release (e.g. CPI, unemployment) due to AI error; confidential microdata exposed through an AI service; AI-005 spreading systematically false statistics at scale. | Immediate; AIGB chair and Director-General (DG) informed within [4] hours; 24/7 escalation |
| S2 High | 4 Major | Material error detected after publication in a secondary release; prompt injection that exposes internal configuration; personal data sent to supplier outside contract. | Start within [4] hours; AIGB chair informed same day |
| S3 Medium | 3 Moderate | Error detected before publication requiring delay; red threshold breach; repeated wrong answers by AI-005 on one topic. | Start within 1 working day |
| S4 Low | 1–2 Negligible/Minor | Isolated wrong outputs corrected by overseers; amber breaches with known cause; near misses. | Within [5] working days; logged |

The shared context defines four severity levels on a five-point impact scale; S4 therefore covers impact levels 1 and 2. Alignment with AIMS-03-01 and AIMS-07-02 to be confirmed [OI-05-05-1].

### Response steps

- Detect and report: anyone who notices a possible AI incident reports it to the AI System Owner or the CBS service desk [confirm channel]; monitoring alerts are routed automatically.

- Register and classify: the AIMS Manager (or AI System Owner for S3/S4) registers the incident in the AI incident register and assigns a severity. If security or personal data are involved, the CISO and DPO are informed at once.

- Contain: pause automatic processing, switch to the fallback method, roll back (AIMS-05-04) or switch off a public service. For S1 the AIGB chair may suspend the system.

- Assess impact: the Head of Methodology assesses effects on published statistics; the DPO assesses whether a personal data breach occurred. A personal data breach is notified to the Autoriteit Persoonsgegevens within 72 hours of CBS becoming aware unless it is unlikely to result in risk to individuals; the 72-hour clock starts at awareness, not at the end of the investigation.

- Correct and communicate: corrections and revisions of published figures follow the CBS revision policy; external communication, including users, Eurostat and the public, is handed off to Communications under AIMS-07-02 AI Incident Communication and External Reporting.

- Recover: restore normal operation after the fix has passed the tests required by its change class.

- Review and learn: post-incident review within [10] working days for S1/S2 and [20] for S3: timeline, root cause (data, model, process, human, supplier), effectiveness of controls, lessons learned. Corrective actions are recorded under AIMS-11-01 Nonconformity and Corrective Action Procedure; risk entries in AIMS-03-02 are updated.

### Escalation and decision matrix

| Action | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Incident lead (role) | AIMS Manager (coordination); CISO if security | AIMS Manager | AI System Owner | AI System Owner |
| Suspend or roll back system | AIGB chair may decide; AI System Owner executes | AI System Owner | AI System Owner | Not normally |
| Inform Director-General (DG) and CBS Management Board | Yes, within [4] hours | Via AIGB chair | No | No |
| Head of Methodology involved | Yes | Yes | If outputs affected | No |
| External communication (AIMS-07-02) | Yes | Assess | Assess | No |
| Post-incident review | Mandatory, AIGB approves closure | Mandatory | Mandatory | Trend analysis quarterly |
| Corrective action (AIMS-11-01) | Mandatory | Mandatory | If root cause systemic | If recurring |

### Incident report content

Each incident record in the AI incident register contains at least: incident ID; AI-ID and model version; date and time of detection and of awareness (relevant for the 72-hour rule); reporter (role); description; severity and impact dimensions affected; personal data involved (yes/no) and DPO assessment; containment actions and times; affected outputs and publications; root cause category; corrections and revisions made; external notifications and communications (with reference to AIMS-07-02); corrective actions with owners (roles) and deadlines; closure date and approver (role).

### Links with other incident processes

One incident may trigger several processes. The AI incident process does not replace them; it ensures that AI-specific aspects (model behaviour, data quality, statistical effect) are covered and that the relevant officers are involved. Security incidents follow the CBS security incident process led by the CISO; personal data breaches follow the CBS data breach procedure led by the DPO; corrections of statistics follow the CBS revision policy. Supplier-related incidents (AI-004, AI-005) also trigger the supplier's notification duties under AIMS-09-01. Should a system become high-risk under the EU AI Act, serious incidents would additionally be reported under Art. 73 within the deadlines set there [verify].

# Records

Monitoring reports, threshold-breach logs, quarterly reviews, event logs, AI incident register, incident reports, post-incident reviews and notification records are kept under AIMS-04-04 Control of Documented Information. Incident records are retained for at least [5] years.

# Related documents

AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-04 AI Deployment and Release Procedure; AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-02-04 AI Concern Reporting Procedure; AIMS-07-02 AI Incident Communication and External Reporting; AIMS-08-02 Human Oversight Procedure; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-10-01 AIMS Monitoring and KPI Framework; AIMS-11-01 Nonconformity and Corrective Action Procedure.

# Open items

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-05-1 | Confirm mapping S1–S4 to impact levels with AIMS-03-01 and AIMS-07-02. | AI Risk and Ethics Officer |
| OI-05-05-2 | Calibrate all bracketed thresholds after six months of monitoring. | AI System Owners with Head of Methodology |
| OI-05-05-3 | Confirm log retention periods with DPO and records management. | DPO |
| OI-05-05-4 | Confirm incident reporting channel and 24/7 escalation arrangements. | CISO |
| OI-05-05-5 | Verify applicability of the Cyberbeveiligingswet to CBS. | CISO |
