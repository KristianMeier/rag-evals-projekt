Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-01

AI System Lifecycle Procedure

| Title | AI System Lifecycle Procedure |
|---|---|
| Document ID | AIMS-05-01 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 8.1; Annex A controls A.6.1.2, A.6.1.3 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose

This procedure sets out how Statistics Netherlands (CBS) plans, controls and documents every AI system from the first idea to its retirement. It gives the AI System Owner, the AI Development Team and the second-line functions one common route with defined stages, stage gates, entry and exit criteria, required records and approvers.

The procedure implements the operational planning and control requirement of ISO/IEC 42001 (clause 8.1) for AI systems, and the controls on objectives for responsible development (A.6.1.2) and on processes for responsible design and development (A.6.1.3). It links the AI lifecycle to the Generic Statistical Business Process Model (GSBPM) so that AI work is governed in the same way as any other change to a statistical production process.

The procedure serves three CBS-specific aims:

- Protect the quality of official statistics. No AI output may influence a published figure unless its effect on accuracy, coherence and comparability has been independently validated (see AIMS-05-03 AI Verification and Validation Procedure).

- Protect statistical confidentiality and individuals. Every system passes impact assessment and data controls before production (AIMS-03-04 AI System Impact Assessment Procedure, AIMS-06-01 Data Management for AI Procedure).

- Keep effort proportionate. Experiments that never feed published statistics follow a lighter route (section 6.6) so that innovation, for example AI-006, is not slowed unnecessarily.

# Scope

This procedure applies to all AI systems within the scope of the AIMS as defined in AIMS-01-03 AIMS Scope Statement, whether CBS develops them, configures them or deploys them from a supplier. It covers the six systems currently registered in AIMS-05-06 AI System Inventory:

| ID | AI system | Stage | Route under this procedure |
|---|---|---|---|
| AI-001 | Automated coding of free-text survey answers to ISCO and NACE | Production | Full route; currently in operation and monitoring |
| AI-002 | ML-based editing and imputation of survey and register data | Production | Full route; currently in operation and monitoring |
| AI-003 | Classification of web-scraped product data for the CPI | Production | Full route; currently in operation and monitoring |
| AI-004 | Internal generative AI assistant for staff | Pilot | Deployer route (section 6.7); pilot under G4/G5 conditions |
| AI-005 | Public-facing AI search/chat assistant for website and StatLine | Planned | Deployer and integrator route (section 6.7); entering G1 |
| AI-006 | Classification of aerial/satellite images for land-use statistics | Experimental | Experimental route (section 6.6) |

Systems that were already in production before this procedure took effect (AI-001, AI-002, AI-003) are brought under the procedure through a retrospective gate review: the AI System Owner assembles the records listed for gates G1 to G5 as far as they exist, and the gaps are recorded as risks in AIMS-03-02 AI Risk Register and Treatment Plan and closed at the next periodic re-evaluation (G6).

Out of scope: purely rule-based algorithms without a learned component (these are covered by the CBS algorithm governance [confirm existing process] and, where applicable, the Dutch Algorithm Register), and personal use of public AI tools, which is governed by AIMS-08-01 AI Acceptable Use Policy.

# References

| Reference | Relevance to this procedure |
|---|---|
| ISO/IEC 42001:2023, clause 8.1 | Operational planning and control: processes for AI systems are planned, criteria are set, and changes are controlled. |
| ISO/IEC 42001:2023, A.6.1.2 | Objectives for responsible development of AI systems are defined and built into the lifecycle (section 6.2). |
| ISO/IEC 42001:2023, A.6.1.3 | Processes for responsible AI system design and development are defined (sections 6.3 to 6.5). |
| ISO/IEC 22989, ISO/IEC 23894, ISO/IEC 42005 | AI lifecycle terminology, AI risk management and AI system impact assessment guidance. |
| Generic Statistical Business Process Model (GSBPM) v5.1 | Reference process model for statistical production (section 6.5). |
| European Statistics Code of Practice; Regulation (EC) No 223/2009; CBS Act | Professional independence, sound methodology, accuracy and reliability, statistical confidentiality. |
| EU AI Act (Regulation (EU) 2024/1689) as amended by the Digital Omnibus on AI (Regulation (EU) 2026/1744) | Classification of AI systems; Art. 50 transparency obligations apply from 2 August 2026; obligations for Annex III high-risk systems apply from 2 December 2027 (see AIMS-12-01 Regulatory Crosswalk). |
| Dutch Algorithm Framework (Algoritmekader); IAMA | Government guidance on responsible algorithm use and the human rights impact assessment used within AIMS-03-04. |

# Terms and definitions

Terms are defined in AIMS-00-02 Terms, Definitions and Abbreviations. The following terms are used with a specific meaning in this procedure:

- Stage gate (G0–G7): a formal decision point at which the approver named in section 6.4 decides whether a system may enter the next lifecycle stage.

- Published statistics: any figure, table, StatLine dataset, press release, experimental statistic or data delivery to Eurostat or another user that CBS releases outside the organisation.

- Significant change: a change to an AI system that may alter its intended purpose, its risk profile or its effect on published statistics (defined in AIMS-05-04 AI Deployment and Release Procedure).

- Experimental route: the reduced set of gates for AI systems that do not feed published statistics or decisions about individuals (section 6.6).

# Roles and responsibilities

| Role | Responsibilities under this procedure |
|---|---|
| AI Governance Board (AIGB) | Approves this procedure. Decides at gate G5 for every system (approval of the impact assessment) and at any gate where a residual risk is rated High. Decides on transfer of an experiment to the full route. |
| AIMS Manager | Owns this procedure. Registers new systems in AIMS-05-06, keeps the gate calendar, checks completeness of gate records, reports gate status to the AIGB and as KPIs to AIMS-10-01. |
| AI System Owner | Accountable for the system through its whole lifecycle. Initiates gates, provides the business case, accepts Low and (with the AI Risk and Ethics Officer) Medium risks, signs the release decision. |
| AI Development Team | Prepares the requirements and design (AIMS-05-02), data, models, code, tests and technical documentation. Does not validate its own work for gate G4. |
| Head of Methodology | Decides at gates G2 (data fitness, jointly with the DPO) and G4 (independent validation). Assigns validators who were not involved in development. |
| AI Risk and Ethics Officer | Screens every proposal at G0, advises on impact assessment scope, co-accepts Medium risks, checks alignment with AIMS-02-03 Responsible AI Principles at G1 and G5. |
| Data Protection Officer (DPO / FG) | Advises on legal basis, DPIA need and data minimisation at G1 and G2; is consulted before any confidential or personal data goes to an external AI service. |
| Chief Information Security Officer (CISO) | Confirms security requirements at G1 and the security test results and BIO2 compliance at G5. |
| Procurement | Applies AIMS-09-02 AI Procurement Requirements Checklist where a system or component is bought (AI-004, AI-005). |
| Communications | Prepares external communication for releases that affect published series or the public (AI-005), in line with AIMS-07-01 AI Transparency Procedure. |

# Procedure

## Overview of the lifecycle

Every AI system passes through nine stages. Stages may overlap in practice (for example data preparation and development are iterative), but a gate decision is needed before a system moves past each gate. The stages and gates are:

| # | Stage | Main activities | Gate at exit |
|---|---|---|---|
| 1 | Inception and business case | Problem statement, statistical need, alternatives without AI, expected benefits, first risk and impact screening, registration in inventory. | G0 Proposal approved |
| 2 | Requirements and design | Intended purpose and users, requirements, performance and fairness targets, human oversight design, architecture, data requirements (AIMS-05-02). | G1 Design approved |
| 3 | Data preparation | Acquisition, legal basis check, labelling, cleaning, splitting, datasheets and provenance (AIMS-06-01, AIMS-06-02). | G2 Data approved |
| 4 | Development and training | Model selection, training, tuning, internal testing, technical documentation, reproducible pipeline. | G3 Ready for validation |
| 5 | Verification and validation | Independent validation including effect on published aggregates (AIMS-05-03). | G4 Validation accepted |
| 6 | Deployment | Release readiness, parallel run, trend-break handling, communication, go-live (AIMS-05-04). | G5 Release to production |
| 7 | Operation and monitoring | Monitoring against thresholds, logging, human oversight, incident handling (AIMS-05-05). | – (continuous) |
| 8 | Re-evaluation | Periodic and event-driven review of performance, risk, impact and continued need. | G6 Continue / change / retire |
| 9 | Retirement | Decommissioning, fallback to the replacement method, archiving and deletion. | G7 Retirement closed |

Changes to a system in operation (retraining, new features, new data sources, change of supplier model version) re-enter the lifecycle at stage 2 or stage 3 depending on their classification in AIMS-05-04 AI Deployment and Release Procedure. A significant change always passes gates G4 and G5 again.

## Objectives for responsible development

CBS sets the following objectives for the development of every AI system. They translate AIMS-02-03 Responsible AI Principles into checkable requirements. Each objective is made concrete per system in the requirements and design document (AIMS-05-02) and is checked at the gate shown.

| Objective | What it means in practice at CBS | Checked at |
|---|---|---|
| O1 Statistical validity | The system improves or maintains the accuracy, coherence and comparability of the statistics it supports. Its effect on published aggregates is measured and documented before use. | G1, G4, G6 |
| O2 Fairness and representativeness | Performance is measured for relevant subgroups (for example occupation groups, regions, small domains, product categories, Caribbean Netherlands where relevant) and does not introduce systematic bias in estimates. | G1, G2, G4 |
| O3 Transparency and explainability | Methods are documented so that a methodologist can explain how outputs arise; public-facing systems disclose that users interact with AI (Art. 50 EU AI Act) and how figures are sourced. | G1, G5 |
| O4 Human oversight | Each system has a defined oversight design: thresholds for automatic processing, review of uncertain cases, override and stop options (AIMS-08-02 Human Oversight Procedure). | G1, G5 |
| O5 Confidentiality and privacy | Microdata stay within the CBS secure environment; outputs pass statistical disclosure control; data protection by design and default is applied. | G1, G2, G5 |
| O6 Security and robustness | Systems meet BIO2 requirements, are tested for robustness and, where relevant, for adversarial input such as prompt injection. | G1, G4, G5 |
| O7 Accountability and traceability | Every model version, dataset version and gate decision can be traced; records are kept as set out in section 7. | All gates |
| O8 Proportionality and sustainability | AI is used only where it adds value over simpler methods; compute and energy use are considered in model choice. | G0, G1 |

Principle names in AIMS-02-03 are maintained by Session 1. If the final principle names differ, the objective codes O1–O8 remain stable and the mapping column in AIMS-05-02 is updated [open item OI-05-01-1].

## Stage descriptions

### Stage 1 – Inception and business case

Any CBS unit may propose an AI system. The proposer completes the inception part of AIMS-05-02 AI Requirements and Design Template, covering the statistical or business need, the current method, why AI is considered, the expected benefit (for example reduced manual coding effort, faster CPI production, lower response burden), the data that would be needed and the people affected. The AIMS Manager registers the proposal in AIMS-05-06 with status "Inception" and assigns the next free AI-ID.

The AI Risk and Ethics Officer performs a screening using the screening questions of AIMS-03-04: does the system process personal data, could outputs influence published statistics, decisions about individuals or businesses, or public information; is it public-facing; does it use a third-party model; could it fall under Annex III or Art. 50 of the EU AI Act? The screening result determines the route (full, deployer or experimental) and the depth of the impact assessment.

### Stage 2 – Requirements and design

The AI Development Team and the AI System Owner complete AIMS-05-02. Key outputs are the intended purpose and intended users (also used for A.9.4), measurable performance and fairness targets agreed with the Head of Methodology, the human oversight design, the data requirements, the architecture and the model choice rationale, including why a simpler or non-AI method is not sufficient. Security and privacy requirements are set with the CISO and DPO. The impact assessment (AIMS-03-05 AI System Impact Assessment Template) is started in this stage and the first risks are entered in AIMS-03-02.

### Stage 3 – Data preparation

Data are acquired and prepared according to AIMS-06-01 Data Management for AI Procedure. The legal basis, purpose limitation and licensing are documented, labels are produced and checked (for AI-001 typically by double coding a sample by experienced coders), datasets are split, and a datasheet and provenance record are completed according to AIMS-06-02 Data Quality and Provenance Standard. Test data are sealed and handed to the validation team before model training starts, so that developers cannot tune on them.

### Stage 4 – Development and training

The AI Development Team trains and tunes models in a reproducible pipeline: code under version control, fixed random seeds where possible, environment definitions, and a model registry entry for each candidate. The team runs its own verification (unit tests, data tests, internal evaluation on the validation split) and writes the technical documentation section of AIMS-05-02. Deviations from the design are logged as design changes and, if they affect targets or risks, reported to the AI System Owner.

### Stage 5 – Verification and validation

Independent validation is carried out by a team assigned by the Head of Methodology following AIMS-05-03. It covers model metrics on the sealed test set, subgroup and small-domain analysis, the effect on published aggregates, comparison with manual coding or editing samples, coherence with existing series and, for LLM-based systems, factual accuracy against StatLine, hallucination, harmful output and prompt-injection tests. The result is a validation report with a clear recommendation: accept, accept with conditions, or reject.

### Stage 6 – Deployment

Deployment follows AIMS-05-04 AI Deployment and Release Procedure: release readiness checklist, parallel run when an AI method replaces an existing method, quantification and communication of any trend break, rollback plan and go-live approval. For public-facing systems, transparency information is prepared under AIMS-07-01 and the Algorithm Register entry is prepared or updated.

### Stage 7 – Operation and monitoring

The system is operated and monitored according to AIMS-05-05 AI Operation, Monitoring and Incident Procedure: metrics and thresholds per use case, drift detection, human override statistics, event logging and incident management. The AI System Owner receives a monthly monitoring summary; threshold breaches trigger the actions defined in AIMS-05-05.

### Stage 8 – Re-evaluation

Each production system is re-evaluated at least once a year, and additionally when one of the following triggers occurs: a monitoring threshold is breached for two consecutive periods; an S1 or S2 incident; a change in the classification used (for example a new ISCO, NACE or COICOP version [verify CBS implementation dates]); a change in data sources or questionnaires; a new supplier model version; a change in law or in the EU AI Act classification; or a request by the AIGB. Re-evaluation reviews performance against targets, the impact assessment, the risk register entries, user feedback and the continued need for the system. It ends at gate G6.

### Stage 9 – Retirement

When G6 decides to retire a system, the AI System Owner prepares a retirement plan: the replacement method and its validation, a parallel period if the replacement changes published series, communication to users, withdrawal of the Algorithm Register entry or its update, archiving of records according to the Public Records Act and the CBS selection list [confirm], deletion of training data copies and model artefacts that are no longer needed, and closing of supplier contracts. Gate G7 confirms that all steps are complete and the inventory status is set to "Retired".

## Stage gates

The table below defines entry and exit criteria, required documents and records, and the approver for each gate. A gate decision is recorded in the gate record (section 7) with date, decision, conditions and the approver's role. Where a gate has conditions, the AIMS Manager tracks them until closure.

Table 1 – Stage gates, criteria and approvers (full route)

| Gate | Entry criteria | Exit criteria | Required documents and records | Approver (role) |
|---|---|---|---|---|
| G0 Proposal approved | Inception section of AIMS-05-02 completed; proposal registered in AIMS-05-06. | Need and benefit are clear Non-AI alternatives considered Screening done and route chosen AI System Owner named (role) | AIMS-05-02 part A Screening result (AIMS-03-04) Inventory entry with AI-ID | AI System Owner, after screening by the AI Risk and Ethics Officer |
| G1 Design approved | G0 passed; requirements and design drafted. | Measurable performance and fairness targets agreed with Head of Methodology Human oversight design defined Security and privacy requirements accepted Impact assessment started; initial risks registered | AIMS-05-02 parts B–F Draft AIMS-03-05 Risk entries in AIMS-03-02 DPIA screening (DPO) | AI System Owner with AI Risk and Ethics Officer; AIGB if any initial risk is High |
| G2 Data approved | Data acquired and prepared. | Legal basis and licence documented Data meet minimum quality requirements of AIMS-06-02 Test set sealed and handed to validators Confidentiality rules applied | Datasheet and provenance record (AIMS-06-02) Data quality report Data access approvals | Head of Methodology and DPO (jointly) |
| G3 Ready for validation | Candidate model selected. | Internal tests passed Technical documentation complete Pipeline reproducible Known limitations listed | AIMS-05-02 technical documentation section Internal test report Model registry entry | AI System Owner (on proposal of the AI Development Team) |
| G4 Validation accepted | G3 passed; validation plan agreed. | Acceptance criteria of AIMS-05-03 met or exceptions justified Effect on published aggregates quantified Independence of validation confirmed | Validation report (AIMS-05-03) Updated risk entries | Head of Methodology |
| G5 Release to production | G4 passed; release readiness checklist completed. | Impact assessment completed and approved Residual risks accepted at the level required by AIMS-03-01 Parallel run and trend-break handling agreed Rollback plan tested Monitoring configured Transparency and Algorithm Register entry prepared | Approved AIMS-03-05 Risk acceptance records (AIMS-03-02) Release readiness checklist (AIMS-05-04) Monitoring plan (AIMS-05-05) CISO security sign-off | AIGB (impact assessment and High risks); AI System Owner signs release |
| G6 Re-evaluation | Annual review date or trigger reached. | Performance against targets reviewed Impact assessment and risks updated Decision: continue, change (re-enter stage 2/3) or retire | Re-evaluation report Updated AIMS-03-05 and AIMS-03-02 Inventory update | AI System Owner with Head of Methodology; AIGB if risk rating rises to High |
| G7 Retirement closed | Retirement decided at G6. | Replacement method live and validated Records archived; data and models deleted or archived Users and Algorithm Register informed | Retirement plan and closure checklist Inventory status "Retired" | AI System Owner; AIMS Manager confirms closure |

Risk acceptance at every gate follows the shared acceptance rules: Low – AI System Owner; Medium – AI System Owner with the AI Risk and Ethics Officer; High – AIGB; Critical – not acceptable and must be treated before the gate can be passed (AIMS-03-01 AI Risk Management Methodology).

## Mapping to the Generic Statistical Business Process Model

CBS manages statistical production along the phases of GSBPM. AI work is therefore planned as a change to one or more GSBPM sub-processes, and the gates of this procedure are aligned with the existing statistical change and quality procedures [confirm CBS process names]. Table 2 shows how lifecycle stages map to GSBPM phases; Table 3 shows where each AI system sits in production.

Table 2 – AI lifecycle stages and GSBPM phases

| AI lifecycle stage | GSBPM phase / sub-process (v5.1) | Note |
|---|---|---|
| 1 Inception and business case | 1 Specify needs (1.1 Identify needs, 1.5 Check data availability, 1.6 Prepare and submit business case) | G0 decision feeds the CBS work programme. |
| 2 Requirements and design | 2 Design (2.3 Design collection, 2.5 Design processing and analysis) | Design of the AI component as part of the process design. |
| 3 Data preparation | 2.4 Design frame and sample; 4 Collect (for new sources such as web scraping or imagery) | Training data are a design artefact, not production output. |
| 4 Development and training | 3 Build (3.2 Reuse or build processing and analysis components) | Model is a processing component. |
| 5 Verification and validation | 3.5 Test production system; 3.6 Test statistical business process | Includes effect on aggregates. |
| 6 Deployment | 3.7 Finalise production system | Parallel run spans 3.6 and the first production cycles. |
| 7 Operation and monitoring | Phases 4–7 where the model runs; overarching quality management | Monitoring per production cycle. |
| 8 Re-evaluation | 8 Evaluate (8.1 Gather evaluation inputs, 8.2 Conduct evaluation, 8.3 Agree an action plan) | Combined with the regular statistical process evaluation. |
| 9 Retirement | 8.3 Agree an action plan; back to 1 Specify needs for the replacement | Archiving per records management. |

Table 3 – Position of each AI system in statistical production

| ID | GSBPM sub-process where the system runs | Statistical consequence of errors |
|---|---|---|
| AI-001 | 5.2 Classify and code | Misclassified occupation or activity shifts estimates by ISCO or NACE group; small groups are most sensitive. |
| AI-002 | 5.3 Review and validate; 5.4 Edit and impute | Biased imputations shift levels and distributions; errors can be invisible in totals but visible in breakdowns. |
| AI-003 | 4.3 Run collection (web scraping); 5.2 Classify and code | Wrong product classification affects elementary aggregates and weights of the CPI and the HICP. |
| AI-004 | Overarching support (not a production step) | No direct effect on statistics; risk of confidentiality breach or incorrect code or text used by staff. |
| AI-005 | 7 Disseminate (7.4 Promote dissemination products, 7.5 Manage user support) | Wrong figures or interpretations given to the public damage trust in CBS. |
| AI-006 | Research outside regular production (potential future 4 Collect / 5 Process) | None while experimental; land-use estimates if later adopted. |

## Proportionality: experimental route

An AI system may follow the experimental route when all of the following conditions are met and confirmed at G0 by the AI Risk and Ethics Officer:

- No output is used in published statistics, including experimental statistics, data deliveries or advice to policy makers.

- No output is used for decisions about individuals, households or businesses.

- Data remain inside the CBS secure research or development environment; no confidential data are sent to external services.

- The experiment is time-boxed (normally at most 12 months, extendable once by the AIMS Manager).

- The system is not public-facing.

Under the experimental route only three gates apply:

| Gate | Requirements | Approver (role) |
|---|---|---|
| EG0 Start | Short proposal (part A of AIMS-05-02), screening, data approval for any personal or confidential data, inventory registration with status "Experimental". | AI System Owner; DPO for personal data |
| EG1 Interim review | At 6 months: confirmation that conditions 1–5 still hold; lessons learned. | AIMS Manager |
| EG2 Close or transfer | Either close (results archived, data deleted) or transfer to the full route at stage 2, with records reused where they meet the full-route standard. | AI System Owner; AIGB for transfer |

Example – AI-006. Classification of aerial and satellite images for land-use statistics is currently experimental. It follows the experimental route as long as its outputs are only compared with existing land-use statistics for research purposes. As soon as CBS intends to publish land-use figures based on AI-006, even labelled as experimental statistics, the system must transfer to the full route and pass G1 to G5, including independent validation of its effect on published land-use estimates.

## Deployer route for third-party AI

For systems where CBS is a deployer or integrator of a model provided by a supplier (AI-004 and AI-005), stages 3 and 4 are adapted:

- Supplier assessment replaces model development: Procurement and the AI System Owner apply AIMS-09-01 AI Supplier and Customer Management Procedure and AIMS-09-02 AI Procurement Requirements Checklist (data location, no training on CBS data, model version control, incident notification, AI Act information duties of the provider).

- Configuration and integration are developed and tested: system prompts, retrieval corpus, guardrails, filters, logging and user interface are treated as CBS-developed components and documented in AIMS-05-02.

- Validation focuses on behaviour in the CBS context: factual accuracy against StatLine, hallucination rate, harmful output and prompt-injection resistance (AIMS-05-03).

- Supplier model updates are changes: a new model version from the supplier is classified and handled under AIMS-05-04.

For AI-004 the pilot runs under G5 conditions set by the AIGB (limited user group, no confidential data, mandatory training per AIMS-04-02 AI Competence and Literacy Programme). Moving from pilot to general availability is a new G5 decision. For AI-005, the Art. 50 transparency obligations of the EU AI Act, which apply since 2 August 2026, must be met before go-live.

## Change control

Changes to planned processes and to AI systems in operation are controlled as follows: the AI System Owner registers the change, the AI Development Team classifies it under AIMS-05-04 (minor, standard or significant), and the change re-enters the lifecycle at the stage indicated. Unintended changes (for example a supplier silently updating a model) are treated as incidents under AIMS-05-05. The consequences of changes are reviewed and, where needed, the impact assessment and risk register are updated before the change is released. Processes outsourced to suppliers remain controlled through AIMS-09-01.

# Records

| Record | Owner (role) | Location | Retention |
|---|---|---|---|
| Inventory entry and status history | AIMS Manager | AIMS-05-06 | Life of system + [10] years |
| Requirements and design document incl. technical documentation | AI System Owner | Document management system [confirm] | Life of system + [10] years |
| Gate records (decision, date, conditions, approver role) | AIMS Manager | Gate register [confirm tool] | Life of system + [10] years |
| Screening and impact assessment | AI Risk and Ethics Officer | AIMS-03-05 records | Per AIMS-04-04 |
| Validation report | Head of Methodology | Methodology archive | Life of system + [10] years |
| Re-evaluation and retirement reports | AI System Owner | Document management system | Per CBS selection list [confirm] |

All records are controlled according to AIMS-04-04 Control of Documented Information. Retention periods in brackets are proposals pending the CBS selection list under the Public Records Act; ten years after retirement is proposed so that the documentation remains available should a system later be classified as high-risk under the EU AI Act.

# Related documents

- AIMS-00-02 Terms, Definitions and Abbreviations

- AIMS-02-03 Responsible AI Principles; AIMS-02-02 AI Governance Roles and Responsibilities

- AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan

- AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-05 AI System Impact Assessment Template

- AIMS-05-02 AI Requirements and Design Template; AIMS-05-03 AI Verification and Validation Procedure

- AIMS-05-04 AI Deployment and Release Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory

- AIMS-06-01 Data Management for AI Procedure; AIMS-06-02 Data Quality and Provenance Standard

- AIMS-07-01 AI Transparency Procedure; AIMS-08-02 Human Oversight Procedure

- AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-09-02 AI Procurement Requirements Checklist

- AIMS-10-01 AIMS Monitoring and KPI Framework; AIMS-12-01 Regulatory Crosswalk

# Open items

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-01-1 | Align objective codes O1–O8 with final principle names in AIMS-02-03. | AIMS Manager with Session 1 output |
| OI-05-01-2 | Confirm CBS names of existing statistical change and quality procedures to which gates are linked. | Head of Methodology |
| OI-05-01-3 | Confirm gate register tool and document management system. | AIMS Manager |
| OI-05-01-4 | Confirm retention periods against the CBS selection list (Public Records Act). | AIMS Manager with records management |
| OI-05-01-5 | Verify CBS implementation dates for new classification versions (e.g. NACE Rev. 2.1, COICOP 2018) as re-evaluation triggers. | Head of Methodology |
| OI-05-01-6 | Confirm the scope boundary with existing algorithm governance for rule-based algorithms. | AI Risk and Ethics Officer |
