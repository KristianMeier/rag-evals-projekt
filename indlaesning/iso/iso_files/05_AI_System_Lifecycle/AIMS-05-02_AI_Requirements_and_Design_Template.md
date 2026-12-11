Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-02

AI Requirements and Design Template

| Title | AI Requirements and Design Template |
|---|---|
| Document ID | AIMS-05-02 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A controls A.6.2.2, A.6.2.3, A.6.2.7, A.9.4 (supports A.6.1.2, A.6.1.3) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose and use of this template

This template records the requirements, design and technical documentation of one AI system. It is completed by the AI Development Team together with the AI System Owner and is the main evidence for gates G0, G1 and G3 of AIMS-05-01 AI System Lifecycle Procedure. Part G is written so that it can serve as technical documentation in the sense of Annex IV of the EU AI Act if the system is ever classified as high-risk.

Guidance is shown in italics; replace it with system-specific text. Fields that do not apply are marked "N/A – reason". Keep one copy per AI-ID and update it under version control at each significant change (AIMS-05-04 AI Deployment and Release Procedure). Terms follow AIMS-00-02 Terms, Definitions and Abbreviations.

| Part | Content | Gate | Lead (role) |
|---|---|---|---|
| A | Identification and inception | G0 | AI System Owner |
| B | Intended purpose and intended users (A.9.4) | G1 | AI System Owner |
| C | Requirements and targets (A.6.2.2) | G1 | AI Development Team with Head of Methodology |
| D | Human oversight and explainability design | G1 | AI System Owner |
| E | Data requirements | G1 (confirmed at G2) | AI Development Team |
| F | Architecture, model choice, security and privacy by design (A.6.2.3) | G1 | AI Development Team with CISO and DPO |
| G | Technical documentation (A.6.2.3, A.6.2.7) | G3, updated at G5 | AI Development Team |

# Part A – Identification and inception

| Field | Guidance | Entry |
|---|---|---|
| AI-ID and name | Taken from AIMS-05-06 AI System Inventory. | [Enter] |
| AI System Owner (role and unit) | Role and organisational unit, no personal names. | [Enter] |
| Statistical or business need | Which statistic, process or service is concerned; what problem exists today (cost, timeliness, quality, respondent burden). | [Enter] |
| Current method | How the task is done now (e.g. manual coding by coders, rule-based editing). | [Enter] |
| Non-AI alternatives considered | Why a simpler method (rules, lookup tables, classical statistics) is not sufficient. | [Enter] |
| Expected benefits | Quantified where possible, e.g. share of records coded automatically, hours saved, publication earlier. | [Enter] |
| CBS role and route | Developer/provider, deployer or both; full, deployer or experimental route (AIMS-05-01 section 6). | [Enter] |
| Screening result | Outcome of screening by the AI Risk and Ethics Officer under AIMS-03-04, including provisional EU AI Act classification. | [Enter] |

# Part B – Intended purpose and intended users

This part defines what the system is for and who uses it. It is the basis for validation, for the acceptable use rules in AIMS-08-01 AI Acceptable Use Policy and for transparency information under AIMS-07-01 AI Transparency Procedure. Anything outside the intended purpose is a non-intended use.

| Field | Guidance | Entry |
|---|---|---|
| Intended purpose | One paragraph: the task, the output, how the output is used in production. Example AI-001: "assign ISCO-08 and NACE codes to free-text answers in [survey]; codes above the confidence threshold are used without review, others are routed to coders". | [Enter] |
| Intended users and operators | Roles that operate or rely on the output (coders, analysts, CPI team, staff, public users of the website). | [Enter] |
| Affected persons | Respondents, businesses, public users; note whether individual-level decisions are taken (normally none for statistical use). | [Enter] |
| Context and conditions of use | Survey waves, frequency, data volumes, languages (Dutch, English, Papiamentu for Caribbean Netherlands where relevant). | [Enter] |
| Foreseeable misuse and non-intended uses | E.g. using AI-005 answers as official figures without the StatLine source; using AI-002 imputations for individual-level analyses. | [Enter] |
| Limitations communicated to users | Known weaknesses, classes or domains with lower quality, required human checks. | [Enter] |

# Part C – Requirements and targets

## Functional and non-functional requirements

| Req. ID | Requirement (testable) | Type | Priority |
|---|---|---|---|
| FR-01 | e.g. The system returns a code and a calibrated confidence score per record. | Functional | Must |
| FR-02 | e.g. Records below threshold t are routed to the manual coding queue. | Functional | Must |
| NFR-01 | e.g. Processing of a monthly batch of [n] records within [x] hours. | Performance | Must |
| NFR-02 | e.g. Each output is traceable to model version and input record ID. | Traceability | Must |
| NFR-03 | e.g. Availability [99]% during the production window. | Availability | Should |

## Performance and fairness targets

Targets are agreed with the Head of Methodology before development and become the acceptance criteria in AIMS-05-03 AI Verification and Validation Procedure. State the metric, the level, the data on which it is measured and the subgroups.

| Metric | Target | Measured on | Subgroups |
|---|---|---|---|
| e.g. Precision of automatically coded records | ≥ [95]% at 4-digit level | Sealed test set; monthly audit sample | ISCO major groups, survey mode |
| e.g. Relative bias of published aggregate | ≤ [0.5]% vs. reference method | Parallel-run data | Publication domains incl. small domains |
| e.g. Factual accuracy of figures (LLM) | ≥ [98]% | Evaluation set from StatLine | Topics, languages |
| Fairness metric | Max. gap between subgroups ≤ [x] pp | Test set | Defined with AI Risk and Ethics Officer |

# Part D – Human oversight and explainability design

| Field | Guidance | Entry |
|---|---|---|
| Level of automation | Fully automatic above threshold, human review below threshold, human-in-the-loop for all outputs, or advisory only. | [Enter] |
| Oversight measures | Who reviews what, how often, with which tools; override and stop options; link to AIMS-08-02 Human Oversight Procedure. | [Enter] |
| Override recording | How overrides are logged so that override rates can be monitored (AIMS-05-05). | [Enter] |
| Explainability needs | Per audience: methodologists (global feature importance, error analysis), coders (top-3 candidate codes with scores), public (plain-language explanation, source citation). | [Enter] |
| Competence of overseers | Training needed (AIMS-04-02 AI Competence and Literacy Programme). | [Enter] |

# Part E – Data requirements

| Field | Guidance | Entry |
|---|---|---|
| Data sources and categories | Survey, register, web-scraped, imagery, synthetic, prompts/outputs (AIMS-06-01). | [Enter] |
| Legal basis and purpose | CBS Act, GDPR basis, licences or terms of use; confirmed by DPO. | [Enter] |
| Labelling needs | Source of labels, coder instructions, double-coding sample size. | [Enter] |
| Quality requirements | Minimum requirements per AIMS-06-02 Data Quality and Provenance Standard; representativeness of subgroups. | [Enter] |
| Split and test-set sealing | Time-based or random split; who holds the sealed test set. | [Enter] |

# Part F – Architecture, model choice, security and privacy by design

| Field | Guidance | Entry |
|---|---|---|
| Architecture overview | Components, data flows, environments (development, acceptance, production), interfaces with production systems; add a diagram. | [Enter] |
| Model choice rationale | Candidates compared (e.g. logistic regression, gradient boosting, transformer), reasons for choice: accuracy, explainability, cost, energy, maintainability. | [Enter] |
| Third-party components | Supplier models, APIs, open-source libraries with versions and licences; link to AIMS-09-01. | [Enter] |
| Security by design | BIO2 controls, access control, secrets management, input validation, prompt-injection defences, logging; confirmed by CISO. | [Enter] |
| Privacy by design | Data minimisation, pseudonymisation, processing inside CBS secure environment, DPIA reference; confirmed by DPO. | [Enter] |
| Statistical confidentiality | Disclosure control on outputs; restrictions on exporting models trained on microdata (AIMS-06-01). | [Enter] |

# Part G – Technical documentation

Part G is the technical documentation of the system. Its structure follows the elements that Annex IV of the EU AI Act asks of providers of high-risk systems, so that no restructuring is needed if a system is reclassified (high-risk obligations for Annex III systems apply from 2 December 2027 under the Digital Omnibus on AI). It also meets A.6.2.3 and A.6.2.7. It is completed at G3 and updated at G5 and at each change.

| # | Element | Content required |
|---|---|---|
| G1 | General description | Intended purpose (from Part B), provider and version, how the system interacts with other software and hardware, versions of relevant software, forms in which it is deployed, user interface description, instructions for use. |
| G2 | Development process and design | Methods and steps of development, use of pre-trained or third-party components, design specifications and key choices with rationale, assumptions, what the system optimises for and trade-offs made. |
| G3 | Data | Datasheets and provenance records (AIMS-06-02), labelling procedures, cleaning and preparation steps (AIMS-06-01), training, validation and test set descriptions. |
| G4 | Human oversight | Oversight measures from Part D and technical means that help users interpret outputs. |
| G5 | Validation and testing | Validation report reference (AIMS-05-03), metrics, results per subgroup, robustness and cybersecurity tests, test logs with dates and approver role. |
| G6 | Performance and limitations | Expected levels of accuracy, known limitations, foreseeable unintended outcomes, risks to fundamental rights and statistical quality. |
| G7 | Risk management | Reference to entries in AIMS-03-02 and the impact assessment (AIMS-03-05). |
| G8 | Lifecycle changes | Change log of model versions, retraining, data changes and their validation (AIMS-05-04). |
| G9 | Standards applied | ISO/IEC 42001, ISO/IEC 23894, BIO2, harmonised standards if any. |
| G10 | Monitoring and logging | Monitoring plan, thresholds and event logs (AIMS-05-05); post-deployment evaluation plan. |
| G11 | Records for deployers and users | Instructions for use and transparency information (AIMS-07-01); for supplier models, information received from the provider. |

# Records, related documents and open items

Records: the completed template is a controlled record under AIMS-04-04 Control of Documented Information, kept for the life of the system plus [10] years.

Related documents: AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-06 AI System Inventory; AIMS-03-05 AI System Impact Assessment Template; AIMS-06-01 Data Management for AI Procedure; AIMS-06-02 Data Quality and Provenance Standard; AIMS-08-01 AI Acceptable Use Policy; AIMS-08-02 Human Oversight Procedure; AIMS-09-01 AI Supplier and Customer Management Procedure.

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-02-1 | Confirm retention period of [10] years after retirement. | AIMS Manager |
| OI-05-02-2 | Confirm whether Papiamentu or other languages are relevant for AI-001 and AI-005 in Caribbean Netherlands. | AI System Owners |
| OI-05-02-3 | Target values in brackets are examples; final values are set per system at G1. | Head of Methodology |
