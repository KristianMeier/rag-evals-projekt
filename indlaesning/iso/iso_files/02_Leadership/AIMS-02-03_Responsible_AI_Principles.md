Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-02-03 Responsible AI Principles

| Document ID | AIMS-02-03 |
|---|---|
| Title | Responsible AI Principles |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AI Risk and Ethics Officer |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 5.2 (policy content); Annex A controls A.2.2, A.6.1.2, A.6.1.3 (with AIMS-05-01) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AI Risk and Ethics Officer | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This document sets out the ten Responsible AI Principles that CBS applies to every AI system it develops, buys or uses. For each principle it states what the principle means at CBS, the behaviours required, how compliance is evidenced, and the link to the European Statistics Code of Practice and to Annex A of ISO/IEC 42001:2023. The principles give substance to commitment 2 of the AI Policy AIMS-02-01 AI Policy and are the basis for the objectives for responsible development of AI systems (control A.6.1.2), which AIMS-05-01 AI System Lifecycle Procedure turns into lifecycle process steps (control A.6.1.3).

# 2 Scope

The principles apply to all AI systems within the scope of AIMS-01-03 AIMS Scope Statement, at every lifecycle stage, and to all staff and suppliers involved. They apply proportionately: an experimental system such as AI-006 needs lighter evidence than a production system feeding official statistics such as AI-001 to AI-003, but no principle is ever switched off.

# 3 References

- ISO/IEC 42001:2023 controls A.2.2, A.6.1.2, A.6.1.3 and the Annex A controls listed per principle; Annex C (potential AI-related organisational objectives).

- European Statistics Code of Practice (2017 edition), principles 1 to 16; Regulation (EC) No 223/2009.

- EU AI Act (in particular Articles 4, 13, 14, 15 and 50); GDPR Articles 5, 25 and 35.

- Dutch Algorithm Framework (Algoritmekader); IAMA.

# 4 Terms

Terms are defined in AIMS-00-02 Terms, Definitions and Abbreviations.

# 5 Roles and responsibilities

- AI Risk and Ethics Officer: owns this document, interprets the principles and advises on conflicts between them.

- AI System Owner: ensures that the evidence for each principle is available for their system.

- AI Development Team: applies the required behaviours in design, development and operation.

- Head of Methodology, DPO / FG, CISO: assess the evidence for the principles in their domain (accuracy, privacy, security).

- AI Governance Board (AIGB): approves the principles and decides on conflicts that cannot be resolved at system level.

# 6 The CBS Responsible AI Principles

## 6.1 Overview

| ID | Principle | In one sentence | Most relevant systems |
|---|---|---|---|
| RAI-01 | Professional independence and impartiality | AI never steers what CBS publishes or for whom. | All; AI-005 |
| RAI-02 | Statistical confidentiality | AI never reveals information on individual persons or businesses. | AI-001, AI-002, AI-004, AI-005 |
| RAI-03 | Accuracy and reliability | AI outputs used in statistics are validated, monitored and fit for purpose. | AI-001, AI-002, AI-003, AI-006 |
| RAI-04 | Fairness and non-discrimination | AI does not systematically disadvantage or misrepresent groups. | AI-001, AI-002, AI-005 |
| RAI-05 | Transparency and explainability | CBS is open about its AI use and can explain how AI-based results are produced. | All |
| RAI-06 | Human oversight | Competent people remain in control of every AI system. | All |
| RAI-07 | Robustness, safety and security | AI systems keep working correctly under stress and attack, and fail safely. | AI-005, AI-003 |
| RAI-08 | Privacy and data protection | Personal data in AI are processed lawfully, minimally and securely. | AI-001, AI-002, AI-004 |
| RAI-09 | Accountability | For every AI system and decision someone is clearly responsible, and records show it. | All |
| RAI-10 | Sustainability and proportionality | AI is used only where its benefit justifies its cost, energy use and burden. | AI-004, AI-005, AI-006 |

## 6.2 Principles in detail

### 6.2.1 RAI-01 Professional independence and impartiality

| Aspect | Content |
|---|---|
| What it means at CBS | CBS decides independently on methods, content and timing of its statistics. AI must not introduce influence from suppliers, users or political actors, and must treat all users equally. For AI-005 this means answers present CBS statistics neutrally, without opinion or policy advice. |
| Required behaviours | Method choices for AI in statistics are made and documented by CBS methodologists, not by suppliers. AI-005 is configured to answer only from CBS sources and to decline requests for political opinions or forecasts not published by CBS. No early or privileged access to statistical results through AI tools. |
| How it is evidenced | Method approval by the Head of Methodology. AI-005 system prompt, test set with impartiality cases, and test results. Supplier contract clauses (AIMS-09-02). |
| Links | ESS Code of Practice: Principle 1 (professional independence); Principle 6 (impartiality and objectivity). ISO/IEC 42001 Annex A: A.2.2 (AI policy), A.5.5 (societal impacts), A.10.3 (suppliers). |

### 6.2.2 RAI-02 Statistical confidentiality

| Aspect | Content |
|---|---|
| What it means at CBS | Data on individual persons and businesses are used only for statistical purposes and must never be disclosed, directly or indirectly, through AI training data, model artefacts, prompts, logs or outputs. |
| Required behaviours | Confidential microdata are only processed by AI systems approved for that data classification and hosted in approved environments. Staff do not enter confidential data into AI-004 unless the system is approved for that classification (AIMS-08-01). Trained models and generated outputs are checked for disclosure risk before they leave the secure environment. |
| How it is evidenced | Data classification in AIMS-05-06; disclosure risk check records. AI-004 configuration and usage monitoring. Supplier data-processing agreements. |
| Links | ESS Code of Practice: Principle 5 (statistical confidentiality and data protection). ISO/IEC 42001 Annex A: A.4.3 (data resources), A.7.2–A.7.6 (data for AI systems), A.10.3 (suppliers). |

### 6.2.3 RAI-03 Accuracy and reliability

| Aspect | Content |
|---|---|
| What it means at CBS | AI outputs that feed official statistics must be accurate enough for the statistical purpose, and their effect on published figures must be measured and documented. Quality must be maintained over time despite changes in data or the world. |
| Required behaviours | Acceptance criteria (for example coding accuracy per classification level, imputation bias on key aggregates) are set before development (AIMS-05-02). Independent validation before production and after significant change (AIMS-05-03). Ongoing monitoring of drift and of quality indicators, with thresholds that trigger review (AIMS-05-05). |
| How it is evidenced | Validation reports signed by the Head of Methodology. Monitoring dashboards and threshold breaches. Quality reports for affected statistics mentioning AI use. |
| Links | ESS Code of Practice: Principle 7 (sound methodology); Principle 8 (appropriate statistical procedures); Principle 12 (accuracy and reliability). ISO/IEC 42001 Annex A: A.6.2.4 (verification and validation), A.6.2.6 (operation and monitoring), A.7.4 (data quality). |

### 6.2.4 RAI-04 Fairness and non-discrimination

| Aspect | Content |
|---|---|
| What it means at CBS | AI must not produce systematically worse results for particular groups, such as respondents writing in non-standard Dutch, small businesses, or regions such as the Caribbean Netherlands, in ways that distort statistics about them or treat users unequally. |
| Required behaviours | Identify relevant groups during impact assessment (AIMS-03-04). Measure performance per group (for example coding accuracy by language background where lawful and available, by region, by business size). Treat disparities above agreed thresholds as risks in AIMS-03-02. |
| How it is evidenced | Group-level performance results in validation reports. Impact assessment section on individuals and groups. Risk entries and treatment actions. |
| Links | ESS Code of Practice: Principle 6 (impartiality and objectivity); Principle 12 (accuracy and reliability). ISO/IEC 42001 Annex A: A.5.4 (impact on individuals and groups), A.5.5 (societal impacts), A.7.4 (data quality). |

### 6.2.5 RAI-05 Transparency and explainability

| Aspect | Content |
|---|---|
| What it means at CBS | The public and users of statistics can find out where CBS uses AI, what for, and how it affects statistics. People interacting with an AI system know it. CBS can explain how AI-derived results are produced at a level suitable for users, peers and supervisors. |
| Required behaviours | Register relevant AI systems in the Algorithm Register and publish an AI overview on the CBS website (AIMS-07-01). Inform users of AI-005 and AI-004 that they interact with AI, and label AI-generated content where required by Art. 50 of the EU AI Act. Describe AI-based methods in statistical metadata and methodological documentation. |
| How it is evidenced | Algorithm Register entries; website page on AI use. AI-005 interface disclosures. Method descriptions and technical documentation (AIMS-05-02). |
| Links | ESS Code of Practice: Principle 15 (accessibility and clarity); Principle 6 (impartiality and objectivity – transparency of methods). ISO/IEC 42001 Annex A: A.6.2.7 (technical documentation), A.8.2 (information for users), A.8.5 (information for interested parties). |

### 6.2.6 RAI-06 Human oversight

| Aspect | Content |
|---|---|
| What it means at CBS | Every AI system has competent people who understand its capabilities and limits, monitor it, can interpret and correct its outputs, and can stop it. AI supports, but does not replace, professional judgement. |
| Required behaviours | Define the oversight model (in-the-loop or on-the-loop) for each system (AIMS-08-02). Ensure overseers have the training and time to perform oversight and are not pushed to accept AI outputs without checking (automation bias). Provide a working stop or fallback procedure for each production system. |
| How it is evidenced | Oversight model in AIMS-05-02 and AIMS-08-02. Training records (AIMS-04-02). Test of the stop/fallback procedure. |
| Links | ESS Code of Practice: Principle 4 (commitment to quality); Principle 7 (sound methodology). ISO/IEC 42001 Annex A: A.9.2 (processes for responsible use), A.9.3 (objectives for responsible use), A.9.4 (intended use). |

### 6.2.7 RAI-07 Robustness, safety and security

| Aspect | Content |
|---|---|
| What it means at CBS | AI systems keep performing as intended when inputs are unusual, data sources change or attackers try to manipulate them, and they fail in a safe and visible way. This covers web data changes (AI-003), prompt injection (AI-005) and model or data poisoning. |
| Required behaviours | Include AI-specific threats in security risk assessment with the CISO. Test with unexpected and adversarial inputs before release. Log events so that incidents can be detected and investigated (AIMS-05-05). |
| How it is evidenced | Security assessment and penetration/red-team test results. Event logs and incident records. Rollback test records. |
| Links | ESS Code of Practice: Principle 5 (statistical confidentiality and data protection – security); Principle 8 (appropriate statistical procedures). ISO/IEC 42001 Annex A: A.6.2.4 (verification and validation), A.6.2.6 (operation and monitoring), A.6.2.8 (event logs). |

### 6.2.8 RAI-08 Privacy and data protection

| Aspect | Content |
|---|---|
| What it means at CBS | Personal data are processed by AI only with a lawful basis, for statistical purposes, limited to what is needed, and protected by design. The privacy rights of respondents and staff are respected, including in prompts and logs of generative AI. |
| Required behaviours | Carry out a DPIA, embedded in the impact assessment, where personal data are processed in a way likely to cause high risk. Apply data minimisation and pseudonymisation in training data. Set retention periods for prompts, logs and training data. |
| How it is evidenced | DPIA and DPO advice. Register of processing activities entry. Retention settings and data flow diagrams. |
| Links | ESS Code of Practice: Principle 5 (statistical confidentiality and data protection); Principle 2 (mandate for data collection and access to data). ISO/IEC 42001 Annex A: A.5.4 (impact on individuals), A.7.3 (acquisition of data), A.7.5 (data provenance). |

### 6.2.9 RAI-09 Accountability

| Aspect | Content |
|---|---|
| What it means at CBS | For every AI system there is a named AI System Owner (by role) and for every AIMS decision there is a record of who decided, on what basis. CBS can account for its AI use to the CCS, Parliament, supervisors and the public. |
| Required behaviours | Assign an AI System Owner before development or purchase starts. Record decisions (risk acceptance, release, exceptions) in the required records. Allocate responsibilities with suppliers in contracts. |
| How it is evidenced | AI System Inventory AIMS-05-06. AIGB minutes and decision log. Supplier contracts and responsibility matrix. |
| Links | ESS Code of Practice: Principle 4 (commitment to quality); Principle 1 (professional independence – accountability of the head of the statistical authority). ISO/IEC 42001 Annex A: A.3.2 (roles and responsibilities), A.6.1.2 (objectives for responsible development), A.10.2 (allocating responsibilities). |

### 6.2.10 RAI-10 Sustainability and proportionality

| Aspect | Content |
|---|---|
| What it means at CBS | AI is used only where it gives a clear benefit over simpler methods, and the choice of model takes into account energy and resource use, cost and the burden on respondents. Climate change is a relevant issue for the CBS AIMS (AIMS-01-01). |
| Required behaviours | Compare the AI option with a simpler baseline in the requirements stage. Prefer smaller or shared models where performance is comparable. Record compute and, where available, energy information for training and operation (AIMS-04-01). |
| How it is evidenced | Baseline comparison in AIMS-05-02. Compute and energy records. Supplier responses. |
| Links | ESS Code of Practice: Principle 10 (cost effectiveness); Principle 9 (non-excessive burden on respondents). ISO/IEC 42001 Annex A: A.4.4 (tooling resources), A.4.5 (system and computing resources), A.6.1.2 (objectives for responsible development). |

## 6.3 Applying the principles

### 6.3.1 In the AI system life cycle

The principles are applied at each gate of the life cycle in AIMS-05-01 AI System Lifecycle Procedure: at inception (screening against all ten principles), in requirements and design (AIMS-05-02: each principle translated into measurable requirements), in verification and validation (AIMS-05-03), at release (AIMS-05-04) and in operation (AIMS-05-05). The impact assessment template AIMS-03-05 contains a section per principle.

### 6.3.2 When principles conflict

Principles can pull in different directions, for example accuracy against explainability (a deep model versus a simpler interpretable one), transparency against confidentiality (publishing model details that could reveal data), or accuracy against sustainability (a much larger model for a small gain). The AI System Owner documents the trade-off and the chosen balance in the impact assessment. Confidentiality (RAI-02) and independence (RAI-01) are never traded off against other principles. If the AI Risk and Ethics Officer disagrees with the balance, the AIGB decides.

# 7 Records

- Approved principles and change history.

- Evidence per principle per AI system, as listed above, held in the system files.

- Documented trade-off decisions and AIGB rulings.

# 8 Related documents

AIMS-02-01 AI Policy; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-05 AI System Impact Assessment Template; AIMS-04-01 AI Resources Documentation; AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-02 AI Requirements and Design Template; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-05 AI Operation Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory; AIMS-07-01 AI Transparency Procedure; AIMS-08-01 AI Acceptable Use Policy; AIMS-08-02 Human Oversight Procedure; AIMS-09-02 AI Procurement Requirements Checklist.
