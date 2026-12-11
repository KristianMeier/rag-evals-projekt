Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-00-02 Terms, Definitions and Abbreviations

| Document ID | AIMS-00-02 |
|---|---|
| Title | Terms, Definitions and Abbreviations |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 3 (terms and definitions); supports all clauses and Annex A controls |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This document gives one shared vocabulary for the CBS AI Management System (AIMS). All AIMS documents refer to it instead of defining terms themselves. Where a term has a meaning in a standard or in law, the meaning below is a paraphrase with the source shown; the source text prevails if there is a difference.

# 2 Scope

The terms apply to all documents in the CBS_AIMS_ISO42001 document set and to records produced under them. They cover general AI terms, roles used in the EU AI Act and ISO/IEC 22989, and CBS-specific statistical terms that appear in impact assessments, risk records and the AI system inventory.

# 3 References

- ISO/IEC 42001:2023, clause 3 (terms and definitions) and Annex B (implementation guidance).

- ISO/IEC 22989:2022 Artificial intelligence concepts and terminology.

- ISO/IEC 23894:2023 Guidance on AI risk management; ISO/IEC 42005:2025 AI system impact assessment; ISO 31000:2018.

- Regulation (EU) 2024/1689 (EU AI Act), Article 3, as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI).

- Regulation (EC) No 223/2009 on European statistics; European Statistics Code of Practice (2017 edition); CBS Act.

# 4 Terms and definitions

Conventions: "AI system" in AIMS documents always refers to an entry in AIMS-05-06 AI System Inventory, identified by its ID (AI-001 to AI-006 at the time of writing). Role names in bold are the fixed AIMS roles defined in AIMS-02-02 AI Governance Roles and Responsibilities.

## 4.1 AI and AI management terms

| Term | Meaning at CBS (paraphrased) | Source |
|---|---|---|
| AI system | A machine-based system that, for explicit or implicit objectives, infers from the input it receives how to produce outputs such as predictions, content, recommendations or decisions, and that may operate with some autonomy and adapt after deployment. At CBS this includes ML models embedded in statistical production (AI-001 to AI-003, AI-006) and LLM-based assistants (AI-004, AI-005). | EU AI Act Art. 3(1); ISO/IEC 22989 |
| AI model | The trained mathematical component (for example a gradient boosting model or a neural network) that an AI system uses to produce outputs. One AI system may contain several models and non-AI software. | ISO/IEC 22989 |
| General-purpose AI (GPAI) model | An AI model trained on broad data that can competently perform a wide range of tasks and can be integrated into many downstream systems, such as the third-party LLMs used by AI-004 and AI-005. | EU AI Act Art. 3(63) |
| Provider | The organisation that develops an AI system or model, or has it developed, and places it on the market or puts it into service under its own name, whether for payment or free of charge. Developing a system for own use and putting it into service counts. | EU AI Act Art. 3(3); ISO/IEC 22989 (AI provider) |
| Deployer | An organisation that uses an AI system under its own authority in a professional context. CBS is a deployer of every AI system it uses in production or pilot. | EU AI Act Art. 3(4) |
| Developer / AI producer | The party that designs, builds, trains and tests an AI system or model. At CBS this is normally the AI Development Team. | ISO/IEC 22989 (AI producer) |
| AI subject | A person or group affected by an AI system without necessarily using it, for example respondents whose free-text answers are coded by AI-001. | ISO/IEC 22989 |
| Data provider | A party that supplies data used to develop, test or operate an AI system. CBS is a data provider to its own systems and, through remote access, to external researchers. | ISO/IEC 22989 (AI partner – data supplier) |
| Intended purpose | The use for which an AI system is meant, including the context and conditions of use, as described by the provider in documentation and instructions. Recorded for each system in AIMS-05-02 AI Requirements and Design Template and AIMS-05-06 AI System Inventory. | EU AI Act Art. 3(12) |
| Reasonably foreseeable misuse | Use of an AI system in a way not in line with its intended purpose but that may result from predictable human behaviour or interaction with other systems. | EU AI Act Art. 3(13) |
| Human oversight | Measures that allow competent people to understand, monitor, interpret, override or stop an AI system and its outputs while it is in use. Defined operationally in AIMS-08-02 Human Oversight Procedure. | EU AI Act Art. 14; ISO/IEC 42001 A.9 |
| Human-in-the-loop / on-the-loop | In-the-loop: a person reviews or approves each output before it takes effect (for example low-confidence codes in AI-001). On-the-loop: a person monitors aggregate behaviour and can intervene. | ISO/IEC 22989 (paraphrased) |
| Bias | Systematic difference in the treatment of certain objects, people or groups compared with others. In statistics also systematic deviation of an estimate from the true value. Both meanings are relevant at CBS and must be stated explicitly in assessments. | ISO/IEC 22989; ISO/IEC TR 24027 |
| Data drift / concept drift | Data drift: the distribution of input data changes compared with the training data. Concept drift: the relationship between inputs and the correct output changes (for example new occupations or product types). Both are monitored under AIMS-05-05 AI Operation Monitoring and Incident Procedure. | ISO/IEC 22989 (paraphrased) |
| Explainability | The ability to express the important factors that influenced an AI system output in a way people can understand. | ISO/IEC 22989 |
| Robustness | The ability of an AI system to keep its level of performance under varied, unexpected or adversarial conditions. | ISO/IEC 22989 |
| AI system impact assessment | A documented process to identify, evaluate and address the potential consequences of an AI system for individuals, groups and society over its life cycle. At CBS this integrates the DPIA and IAMA where required; see AIMS-03-04 AI System Impact Assessment Procedure. | ISO/IEC 42001 6.1.4; ISO/IEC 42005 |
| AI risk | The effect of uncertainty on objectives related to AI, expressed as a combination of likelihood and impact on the scales in AIMS-03-01 AI Risk Management Methodology. | ISO 31000; ISO/IEC 23894 |
| Interested party | A person or organisation that can affect, be affected by, or perceive itself to be affected by a CBS decision or activity related to AI. Listed in AIMS-01-02 Interested Parties Register. | ISO/IEC 42001 clause 3 |
| AI management system (AIMS) | The set of interrelated policies, objectives, processes and resources that CBS uses to direct and control the responsible development, provision and use of AI systems. | ISO/IEC 42001 clause 3 |
| Top management | The person or group who directs and controls CBS at the highest level: the Director-General (DG) and the CBS Management Board. | ISO/IEC 42001 clause 3 |
| AI incident | An event in which an AI system malfunctions or is used in a way that causes, or could have caused, harm or a breach of requirements. Severity levels S1–S4 follow AIMS-03-01 AI Risk Management Methodology. | ISO/IEC 42001 A.8.4; EU AI Act Art. 3(49) (serious incident) |
| AI concern | Any worry, suspicion or observation reported by a person about the development, use or effects of an AI system at CBS, whether or not it later proves to be an incident or nonconformity. Handled under AIMS-02-04 AI Concern Reporting Procedure. | ISO/IEC 42001 A.3.3 |
| Statement of Applicability (SoA) | The record of which Annex A controls CBS has selected, the justification for inclusion or exclusion, and their implementation status. See AIMS-03-03 Statement of Applicability. | ISO/IEC 42001 6.1.3 |

## 4.2 CBS and statistical terms

| Term | Meaning at CBS | Source |
|---|---|---|
| Official statistics | Statistics developed, produced and disseminated by CBS under its legal mandate and in line with the European Statistics Code of Practice. | CBS Act; Reg. (EC) 223/2009 |
| Microdata | Data on individual statistical units (persons, households, businesses). Microdata are confidential and may only be used for statistical purposes. | CBS Act; Reg. 223/2009 Art. 3 |
| Register data | Administrative data held by other public bodies (for example the Personal Records Database, tax and benefit registers) that CBS receives under its statutory access rights and uses for statistics. | CBS Act |
| Statistical confidentiality | The legal duty to protect confidential data on individual units and to prevent their direct or indirect disclosure. | Reg. 223/2009 Art. 20; ESS CoP Principle 5 |
| Statistical disclosure control (SDC) | Methods applied to outputs (tables, models, microdata files) so that no individual person or business can be identified. Relevant to AI outputs such as model artefacts or generated text. | CBS methodology |
| StatLine | The CBS public database through which statistical tables are disseminated; the main knowledge base for the planned AI-005 assistant. | CBS |
| Coding (of free text) | Assigning a code from a statistical classification (for example ISCO for occupations, NACE/SBI for economic activities) to a free-text answer. AI-001 automates this task. | CBS methodology |
| Editing and imputation | Editing: detecting and correcting errors or inconsistencies in data. Imputation: estimating values that are missing or rejected. AI-002 applies ML to both. | CBS methodology; GSBPM 5.3–5.4 |
| Web scraping | Automated collection of data, such as product prices and descriptions, from websites. Used as input for AI-003 and the Consumer Price Index. | CBS methodology |
| Remote access | The controlled facility through which authorised external researchers analyse CBS microdata without receiving the files. | CBS |
| Quality framework | The CBS statistical quality management system based on the ESS Code of Practice and the ESS Quality Assurance Framework. | CBS; ESS QAF |

## 4.3 Abbreviations

| Abbreviation | Meaning | Abbreviation | Meaning |
|---|---|---|---|
| AI | Artificial intelligence | IAMA | Impact Assessment Mensenrechten en Algoritmes (Fundamental Rights and Algorithms Impact Assessment) |
| AIGB | AI Governance Board | ISCO | International Standard Classification of Occupations |
| AIMS | AI management system | ISMS | Information security management system |
| AP | Autoriteit Persoonsgegevens (Dutch Data Protection Authority) | KPI | Key performance indicator |
| AVG | Algemene verordening gegevensbescherming (GDPR in Dutch) | LLM | Large language model |
| BIO / BIO2 | Baseline Informatiebeveiliging Overheid (Government Information Security Baseline), version 2 | ML | Machine learning |
| CBS | Centraal Bureau voor de Statistiek (Statistics Netherlands) | NACE / SBI | Statistical classification of economic activities (EU) / Dutch Standard Industrial Classification |
| Cbw | Cyberbeveiligingswet (Dutch Cybersecurity Act implementing NIS2) | NIS2 | Directive (EU) 2022/2555 on network and information security |
| CCS | Centrale Commissie voor de Statistiek (Central Commission for Statistics) | OR | Ondernemingsraad (Works Council) |
| CISO | Chief Information Security Officer | PESTLE | Political, economic, social, technological, legal, environmental (analysis) |
| CPI | Consumer Price Index | RACI | Responsible, accountable, consulted, informed |
| DG | Director-General | RAG | Retrieval-augmented generation |
| DPIA | Data protection impact assessment (GDPR Art. 35) | RDI | Rijksinspectie Digitale Infrastructuur (Dutch Authority for Digital Infrastructure) |
| DPO / FG | Data Protection Officer / Functionaris Gegevensbescherming | SDC | Statistical disclosure control |
| ESS | European Statistical System | SoA | Statement of Applicability |
| ESS CoP | European Statistics Code of Practice | UAVG | Uitvoeringswet AVG (Dutch GDPR Implementation Act) |
| EZ | Ministerie van Economische Zaken (Ministry of Economic Affairs) | Wbk | Wet bescherming klokkenluiders (Whistleblower Protection Act) |
| FRIA | Fundamental rights impact assessment (EU AI Act Art. 27) | ZBO | Zelfstandig bestuursorgaan (autonomous administrative authority) |
| GPAI | General-purpose AI (model) | Wet op het CBS | CBS Act |
| GSBPM | Generic Statistical Business Process Model | Archiefwet | Public Records Act |
| GDPR | General Data Protection Regulation (EU) 2016/679 | S1–S4 | AI incident severity levels (S1 critical to S4 low) |

# 5 Roles and responsibilities

- AIMS Manager: maintains this document, adds terms when new documents or AI systems introduce them, and checks consistency of terms during document review under AIMS-04-04 Control of Documented Information.

- AI Risk and Ethics Officer: confirms risk, impact and ethics terms are in line with AIMS-03-01 AI Risk Management Methodology and AIMS-03-04 AI System Impact Assessment Procedure.

- AI Governance Board (AIGB): approves changes that alter the meaning of a defined term.

# 6 Maintaining the terminology

A document author who needs a term that is not defined here proposes it to the AIMS Manager with a paraphrased meaning and source. Terms from ISO/IEC standards and the EU AI Act are always paraphrased, never copied. Where the EU AI Act and ISO/IEC 22989 use different words for a similar concept (for example "deployer" and "AI customer"), both are listed and AIMS documents use the EU AI Act term when a legal obligation is meant. Dutch legal terms keep their Dutch abbreviation with an English explanation. New or changed terms are released with the next version of this document and announced through AIMS-04-03 AIMS Communication Plan.

# 7 Records

The approved version of this document and its change history are kept under AIMS-04-04 Control of Documented Information. No other records are produced.

# 8 Related documents

All AIMS documents, in particular AIMS-00-01 AIMS Manual, AIMS-02-02 AI Governance Roles and Responsibilities, AIMS-03-01 AI Risk Management Methodology, AIMS-03-04 AI System Impact Assessment Procedure, AIMS-05-06 AI System Inventory and AIMS-12-01 Regulatory Crosswalk.
