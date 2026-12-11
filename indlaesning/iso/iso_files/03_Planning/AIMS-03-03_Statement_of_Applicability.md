Statistics Netherlands (CBS) – AI Management System (ISO/IEC 42001:2023)

Statement of Applicability

| Document ID | AIMS-03-03 |
|---|---|
| Title | Statement of Applicability |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 2026-12-10 |
| ISO/IEC 42001 reference | Clause 6.1.3 (comparison with Annex A and Statement of Applicability); Annex A controls A.2.2–A.10.4 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 2026-12-10 | AIMS Manager | First draft prepared in Session 5 (integration session) of the AIMS documentation project. |

# Purpose

This Statement of Applicability (SoA) records, for every control in Annex A of ISO/IEC 42001:2023, whether it is applicable to the CBS AI Management System, why it is included or excluded, its implementation status, the documents that implement it, the role that owns it and the risks it treats. It also records controls that CBS has added beyond Annex A. The SoA is the output of the comparison required by clause 6.1.3 between the controls selected in risk treatment and the Annex A reference controls.

# Scope

The SoA covers the full AIMS scope defined in AIMS-01-03 AIMS Scope Statement, including all AI systems AI-001 to AI-006. Applicability is determined at AIMS level; where a control applies to only some systems, the justification says so.

# References

- ISO/IEC 42001:2023, clause 6.1.3 and Annex A (controls); Annex B (implementation guidance).

- AIMS-03-01 AI Risk Management Methodology and AIMS-03-02 AI Risk Register and Treatment Plan (risk treatment that selects controls).

- BIO2 version 1.3 and ISO/IEC 27001:2022 Annex A for information security controls that support AI controls.

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Status values used: Implemented – control operating and evidence available; Partially – control designed and partly operating, or operating for some systems only; Planned – control designed or to be designed, with a target date in the implementation roadmap (AIMS-12-02 Implementation Roadmap).

# Roles and responsibilities

| Role | Responsibility |
|---|---|
| AIMS Manager | Maintains the SoA; updates status quarterly; proposes changes to the AIGB. |
| AI Risk and Ethics Officer | Confirms that selected controls match the risk treatment plan; challenges exclusions. |
| Control owners (column "Owner") | Implement and operate the control; provide evidence; report status changes. |
| AI Governance Board (AIGB) | Approves the SoA and every change in applicability. |
| Internal Audit function | Audits controls against the SoA (AIMS-10-02 Internal Audit Procedure and Programme). |

# Statement of Applicability

## Method

- Controls were selected through risk treatment in AIMS-03-02 for each AI system and for the AIMS as a whole.

- The selected controls were compared with all 38 Annex A controls to verify that no necessary control was omitted.

- Each Annex A control was assessed for applicability considering CBS roles (developer/provider, deployer, integrator), the six AI systems, legal requirements and interested party expectations.

- Controls needed to treat CBS-specific risks that Annex A does not cover were added as CBS-specific controls (section 6.4).

- Status reflects the situation on the date of this version, at the start of implementation.

## Risk reference key (provisional)

The "Related risk IDs" column uses provisional risk theme codes. They will be replaced by the risk IDs of AIMS-03-02 AI Risk Register and Treatment Plan once that register is finalised [align with Session 2 output].

| Code | Risk theme | Main AI systems |
|---|---|---|
| RT-01 | Misclassification or systematic bias in automated coding/classification | AI-001, AI-003, AI-006 |
| RT-02 | Imputation or editing error propagating into published statistics | AI-002 |
| RT-03 | Undetected model or data drift degrading output quality | AI-001 to AI-003, AI-006 |
| RT-04 | Breach of statistical confidentiality or personal data via AI inputs, training data or outputs | All, esp. AI-004, AI-005 |
| RT-05 | Inaccurate or fabricated LLM output (hallucination) relied upon | AI-004, AI-005 |
| RT-06 | Third-party (LLM/cloud) supplier dependency, unannounced model change or data transfer | AI-004, AI-005 |
| RT-07 | Insufficient transparency or explainability undermining public trust | AI-002, AI-005 |
| RT-08 | Insufficient competence or AI literacy of staff | All |
| RT-09 | Non-compliance with AI Act, GDPR, CBS Act or Algorithm Register obligations | All, esp. AI-004, AI-005 |
| RT-10 | Ineffective human oversight or automation bias | AI-001, AI-002, AI-004 |
| RT-11 | Poor quality, unclear provenance or unlawful collection of input data (web scraping, imagery) | AI-003, AI-006 |
| RT-12 | Attacks on AI systems (prompt injection, data poisoning, model extraction) | AI-003, AI-004, AI-005 |
| RT-13 | Unmanaged trend breaks in statistical series caused by model change | AI-001 to AI-003, AI-006 |
| RT-14 | Unregistered or shadow AI use outside the AIMS | All (esp. generative AI) |

## Annex A controls

Result: 38 of 38 Annex A controls are applicable; none is excluded. Status: 0 Implemented, 22 Partially, 16 Planned.

Control titles are shortened references to ISO/IEC 42001:2023 Annex A; consult the standard for the full control text.

Table 1 – Applicability of ISO/IEC 42001:2023 Annex A controls

| Control | Short title | Appl. | Justification for inclusion | Status | Implementing document(s) | Owner (role) | Related risk IDs |
|---|---|---|---|---|---|---|---|
| A.2 Policies related to AI |  |  |  |  |  |  |  |
| A.2.2 | AI policy | Y | Required to give direction and commitment for all AI activities; the CBS mandate and public trust require an explicit, DG-signed AI policy. | Partially | AIMS-02-01 | Director-General (DG) | RT-09, RT-14 |
| A.2.3 | Alignment with other organisational policies | Y | AI policy must be consistent with the information security policy (BIO2), privacy policy, quality declaration and the CBS integrity code; conflicts would create gaps in control. | Partially | AIMS-02-01 | AIMS Manager | RT-04, RT-09 |
| A.2.4 | Review of the AI policy | Y | Fast-changing technology and regulation (AI Act, Digital Omnibus) require planned review of the policy; review is input to management review. | Planned | AIMS-02-01 | AIMS Manager | RT-09 |
| A.3 Internal organisation |  |  |  |  |  |  |  |
| A.3.2 | AI roles and responsibilities | Y | Accountability per AI system and a clear first, second and third line are needed for all six AI systems and to meet AI Act deployer duties on oversight. | Partially | AIMS-02-02 | AIMS Manager | RT-10, RT-14 |
| A.3.3 | Reporting of concerns | Y | Staff and external parties must be able to raise concerns about AI safely; builds on existing integrity reporting and the Whistleblower Protection Act. | Partially | AIMS-02-04 | AI Risk and Ethics Officer | RT-07, RT-09 |
| A.4 Resources for AI systems |  |  |  |  |  |  |  |
| A.4.2 | Resource documentation | Y | Resources (data, tools, computing, people) must be documented per AI system to support risk assessment, reproducibility and audits. | Planned | AIMS-04-01 | AI System Owner | RT-03, RT-13 |
| A.4.3 | Data resources | Y | All CBS AI systems depend on survey, register, web-scraped or image data; data resources must be documented per system. | Partially | AIMS-04-01 AIMS-06-01 | AI System Owner | RT-04, RT-11 |
| A.4.4 | Tooling resources | Y | Development frameworks, ML libraries, LLM APIs and MLOps tooling affect quality and security and must be documented. | Planned | AIMS-04-01 | AI System Owner | RT-06, RT-12 |
| A.4.5 | System and computing resources | Y | On-premise and cloud computing for training and inference (incl. GPU capacity for AI-006 and supplier hosting for AI-004/AI-005) must be documented; builds on ISMS asset management. | Partially | AIMS-04-01 | CISO | RT-06, RT-12 |
| A.4.6 | Human resources | Y | Competence of developers, methodologists and users is critical to statistical quality and human oversight. | Partially | AIMS-04-01 AIMS-04-02 | AIMS Manager | RT-08, RT-10 |
| A.5 Assessing impacts of AI systems |  |  |  |  |  |  |  |
| A.5.2 | AI system impact assessment process | Y | A defined impact assessment process is required for all AI systems before production; it also establishes the AI Act classification. | Planned | AIMS-03-04 AIMS-03-05 | AI Risk and Ethics Officer | RT-01, RT-07, RT-09 |
| A.5.3 | Documentation of AI system impact assessments | Y | Impact assessment results must be retained as evidence and for publication decisions (Algorithm Register). | Planned | AIMS-03-04 AIMS-03-05 | AI Risk and Ethics Officer | RT-09 |
| A.5.4 | Assessing impact on individuals or groups of individuals | Y | Coding, imputation and public LLM answers can affect groups of individuals (e.g. misclassified occupations of minority groups) and data subjects. | Planned | AIMS-03-04 AIMS-03-05 | AI System Owner | RT-01, RT-02, RT-04 |
| A.5.5 | Assessing societal impacts of AI systems | Y | Official statistics inform public policy and debate; biased or wrong statistics have societal impact and affect public trust. | Planned | AIMS-03-04 AIMS-03-05 | AI System Owner | RT-02, RT-07, RT-13 |
| A.6 AI system life cycle |  |  |  |  |  |  |  |
| A.6.1.2 | Objectives for responsible development of AI systems | Y | CBS develops AI-001, AI-002, AI-003 and AI-006 itself; responsible development objectives (accuracy, fairness, reproducibility) must guide development. | Partially | AIMS-05-01 AIMS-02-03 | Head of Methodology | RT-01, RT-02 |
| A.6.1.3 | Processes for responsible AI system design and development | Y | A defined development process with stage gates is needed for in-house and integrated systems (AI-005). | Partially | AIMS-05-01 AIMS-02-03 | AIMS Manager | RT-01, RT-03, RT-12 |
| A.6.2.2 | AI system requirements and specification | Y | Requirements including intended use, performance thresholds and oversight needs must be specified for new systems and significant changes. | Planned | AIMS-05-02 | AI System Owner | RT-01, RT-10 |
| A.6.2.3 | Documentation of AI system design and development | Y | Design and development decisions must be documented for reproducibility of statistics and for audit. | Partially | AIMS-05-02 | AI Development Team | RT-13 |
| A.6.2.4 | AI system verification and validation | Y | Verification and independent validation are essential before AI outputs enter official statistics. | Partially | AIMS-05-03 | Head of Methodology | RT-01, RT-02, RT-05 |
| A.6.2.5 | AI system deployment | Y | Controlled release prevents unvalidated models reaching production and enables trend-break management. | Partially | AIMS-05-04 | AI System Owner | RT-03, RT-13 |
| A.6.2.6 | AI system operation and monitoring | Y | Production systems (AI-001 to AI-003) and LLM systems need performance, drift and misuse monitoring. | Partially | AIMS-05-05 | AI System Owner | RT-03, RT-05 |
| A.6.2.7 | AI system technical documentation | Y | Technical documentation is needed for users, auditors, the Algorithm Register and potential supervisory requests. | Planned | AIMS-05-02 AIMS-05-06 | AI Development Team | RT-07, RT-09 |
| A.6.2.8 | AI system recording of event logs | Y | Event logs are needed for traceability of coding/imputation decisions and LLM interactions; builds on BIO2 logging. | Partially | AIMS-05-05 | AI Development Team | RT-04, RT-12 |
| A.7 Data for AI systems |  |  |  |  |  |  |  |
| A.7.2 | Data for development and enhancement of AI systems | Y | Training and enhancement data define model behaviour; data selection and representativeness must be managed. | Partially | AIMS-06-01 | AI System Owner | RT-01, RT-11 |
| A.7.3 | Acquisition of data | Y | CBS acquires data under the CBS Act, from registers, web scraping and image suppliers; lawful and documented acquisition is required. | Partially | AIMS-06-01 | AI System Owner | RT-09, RT-11 |
| A.7.4 | Quality of data for AI systems | Y | Data quality directly affects statistical accuracy; extends existing statistical data quality management. | Partially | AIMS-06-01 AIMS-06-02 | Head of Methodology | RT-02, RT-11 |
| A.7.5 | Data provenance | Y | Provenance must be recorded for reproducibility, confidentiality and lawful reuse of data. | Planned | AIMS-06-01 AIMS-06-02 | AI System Owner | RT-04, RT-11 |
| A.7.6 | Data preparation | Y | Preparation steps (cleaning, labelling, linkage, pseudonymisation) influence results and must be defined and recorded. | Partially | AIMS-06-01 | AI Development Team | RT-01, RT-04 |
| A.8 Information for interested parties of AI systems |  |  |  |  |  |  |  |
| A.8.2 | System documentation and information for users | Y | Users of AI outputs (internal statisticians, staff using AI-004, public users of AI-005) need appropriate documentation and instructions. | Planned | AIMS-07-01 | AI System Owner | RT-05, RT-10 |
| A.8.3 | External reporting | Y | Interested parties, including the public and respondents, must be able to report adverse impacts; supports AI Act and Algorithm Register expectations. | Planned | AIMS-07-02 | Communications | RT-07 |
| A.8.4 | Communication of incidents | Y | Incidents with AI systems may require communication to users, the public, the CCS, Eurostat or supervisors. | Planned | AIMS-07-02 AIMS-05-05 | Communications | RT-05, RT-09 |
| A.8.5 | Information for interested parties | Y | CBS must determine and meet its obligations to inform interested parties (AI Act Art. 50, Algorithm Register, methodological notes). | Planned | AIMS-07-01 | AI System Owner | RT-07, RT-09 |
| A.9 Use of AI systems |  |  |  |  |  |  |  |
| A.9.2 | Processes for responsible use of AI systems | Y | Use of AI by staff (especially generative AI) must follow defined rules to protect confidentiality and quality. | Partially | AIMS-08-01 AIMS-08-02 | AIMS Manager | RT-04, RT-14 |
| A.9.3 | Objectives for responsible use of AI systems | Y | Objectives for responsible use (e.g. human review of outputs, override rates) are needed to steer use of AI-004 and AI-005. | Planned | AIMS-08-01 AIMS-08-02 | AI System Owner | RT-05, RT-10 |
| A.9.4 | Intended use of the AI system | Y | Systems must only be used for their documented intended use; repurposing (e.g. AI-004 for statistical coding) requires reassessment. | Partially | AIMS-08-01 AIMS-08-02 AIMS-05-02 | AI System Owner | RT-10, RT-14 |
| A.10 Third-party and customer relationships |  |  |  |  |  |  |  |
| A.10.2 | Allocating responsibilities | Y | Responsibilities between CBS and LLM/cloud suppliers (AI-004, AI-005) and data suppliers must be allocated contractually. | Partially | AIMS-09-01 AIMS-09-02 | Procurement | RT-06, RT-09 |
| A.10.3 | Suppliers | Y | CBS relies on third-party models, APIs, imagery and tooling; supplier selection and monitoring are needed. | Partially | AIMS-09-01 AIMS-09-02 | Procurement | RT-06, RT-12 |
| A.10.4 | Customers | Y | CBS provides AI-supported outputs and services to users (public users of AI-005, internal customers, Eurostat); their needs and expectations must be considered. CBS does not sell AI systems. | Planned | AIMS-09-01 AIMS-09-02 | AI System Owner | RT-05, RT-07 |

## Exclusions

No Annex A control is excluded. CBS considered excluding A.10.4 (Customers) because it does not sell AI systems. It decided to keep the control because the public uses AI-005, internal statistical divisions rely on AI outputs, and Eurostat and other users receive statistics produced with AI; their expectations must be managed. A.6.2.5 and A.6.2.6 apply to AI-006 only once it leaves the experimental stage; until then they are applied in proportionate form in the experimentation environment.

## CBS-specific controls (not in Annex A)

Annex A is a reference set and is not exhaustive. The following controls address risks specific to a national statistical institute.

Table 2 – CBS-specific controls

| ID | Control | Control description | Status | Implementing document(s) | Owner (role) | Related risk IDs |
|---|---|---|---|---|---|---|
| CBS-C01 | Statistical disclosure control on AI outputs | Outputs of AI systems (coded/imputed microdata, aggregates produced with AI, LLM answers in AI-005) are subject to the CBS statistical disclosure control rules before release; AI-005 retrieves only from published, disclosure-controlled content. | Planned | AIMS-06-01; AIMS-07-01; AIMS-05-04 | Head of Methodology | RT-04 |
| CBS-C02 | Trend-break management | Any model change that may affect published series is assessed for trend-break effects (parallel run, bridging coefficients) and announced to users in advance in line with the CBS revision policy. | Planned | AIMS-05-03; AIMS-05-04; AIMS-07-01 | Head of Methodology | RT-13 |
| CBS-C03 | Methodological validation and approval | AI-based methods are validated and approved by the Head of Methodology, independently of the AI Development Team, before first use in official statistics. | Partially | AIMS-05-03 | Head of Methodology | RT-01, RT-02 |
| CBS-C04 | Reproducibility of published statistics | For each published statistic produced with AI, the model version, data set version and parameters are recorded so the result can be reproduced; records are archived under the Public Records Act. | Partially | AIMS-05-06; AIMS-04-04; AIMS-06-02 | AI System Owner | RT-03, RT-13 |
| CBS-C05 | No confidential data in external AI services | Confidential statistical data and personal data may not be entered in external generative AI services unless a specific assessment and contractual safeguards approved by the CISO and DPO are in place. | Partially | AIMS-08-01; AIMS-09-02 | CISO | RT-04, RT-06 |
| CBS-C06 | Algorithm Register publication | Every AI system in production or public pilot is published in the Dutch Algorithm Register (or a documented exemption is recorded) and kept current. | Planned | AIMS-07-01; AIMS-05-06 | AI System Owner | RT-07, RT-09 |
| CBS-C07 | Safeguarding professional independence | Supplier contracts and AI governance decisions ensure that no external party can determine CBS methods or statistical content; dependency on a single model supplier is assessed annually. | Planned | AIMS-09-01; AIMS-00-01 | AIGB chair | RT-06 |

## Summary per Annex A objective

| Annex A objective | Controls | Applicable | Implemented | Partially | Planned |
|---|---|---|---|---|---|
| A.2 Policies related to AI | 3 | 3 | 0 | 2 | 1 |
| A.3 Internal organisation | 2 | 2 | 0 | 2 | 0 |
| A.4 Resources for AI systems | 5 | 5 | 0 | 3 | 2 |
| A.5 Assessing impacts of AI systems | 4 | 4 | 0 | 0 | 4 |
| A.6 AI system life cycle | 9 | 9 | 0 | 7 | 2 |
| A.7 Data for AI systems | 5 | 5 | 0 | 4 | 1 |
| A.8 Information for interested parties of AI systems | 4 | 4 | 0 | 0 | 4 |
| A.9 Use of AI systems | 3 | 3 | 0 | 2 | 1 |
| A.10 Third-party and customer relationships | 3 | 3 | 0 | 2 | 1 |
| Total | 38 | 38 | 0 | 22 | 16 |

No control is yet rated Implemented because the AIMS is in its design phase. Several controls are rated Partially because existing ISMS, privacy and statistical quality processes already cover part of the requirement. Status will be updated after the operational phase in the roadmap and before the certification stage 1 audit.

## Review of the SoA

The AIMS Manager reviews the SoA at least quarterly for status and at least annually for applicability, and additionally when a new AI system is registered, a system changes stage (for example AI-005 from planned to pilot), the risk register changes materially or legislation changes. Any change in applicability requires AIGB approval.

# Records

- Approved SoA versions with AIGB decision reference.

- Evidence files per control (maintained by control owners, indexed by control ID).

- Quarterly status updates.

# Related documents

- AIMS-00-01 AIMS Manual

- AIMS-03-01 AI Risk Management Methodology

- AIMS-03-02 AI Risk Register and Treatment Plan

- AIMS-12-01 Regulatory Crosswalk

- AIMS-12-02 Implementation Roadmap

- AIMS-10-02 Internal Audit Procedure and Programme

# Approval

| Role | Name | Decision / reference | Date and signature |
|---|---|---|---|
| Chair, AI Governance Board (AIGB) | [name] | AIGB decision [ref.] |  |
| AIMS Manager (prepared by) | [name] | — |  |
| AI Risk and Ethics Officer (reviewed) | [name] | — |  |
