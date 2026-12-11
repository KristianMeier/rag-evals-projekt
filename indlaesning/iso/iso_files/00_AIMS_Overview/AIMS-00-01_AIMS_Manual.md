Statistics Netherlands (CBS) – AI Management System (ISO/IEC 42001:2023)

AIMS Manual

| Document ID | AIMS-00-01 |
|---|---|
| Title | AIMS Manual |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | Director-General (DG), on recommendation of the AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 2026-12-10 |
| ISO/IEC 42001 reference | Clauses 4.4 and 5.1 (primary); overview of clauses 4–10 and Annex A |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 2026-12-10 | AIMS Manager | First draft prepared in Session 5 (integration session) of the AIMS documentation project. |

# Purpose

This manual is the top-level document of the AI Management System (AIMS) of Statistics Netherlands (CBS). It describes how CBS has established, implemented, maintains and continually improves an AIMS that meets the requirements of ISO/IEC 42001:2023. It serves four audiences:

- Top management and the AI Governance Board (AIGB) – as a single view of how AI is governed at CBS and of the commitments they have made.

- AI System Owners, AI Development Teams and support functions – as a map that shows which procedure, template or record applies to their work.

- Internal Audit and the external certification body – as the entry point for audits: it lists the AIMS processes, how they interact (clause 4.4) and where each requirement of clauses 4 to 10 and each Annex A control is implemented.

- Interested parties such as the Central Commission for Statistics (CCS) – as an explanation of how CBS protects professional independence, statistical confidentiality and public trust when it uses AI.

The manual does not repeat the content of the underlying documents. Where detail is needed it refers to the document that holds it, in the form "AIMS-05-03 AI Verification and Validation Procedure".

# Scope

The formal scope of the AIMS is set out in AIMS-01-03 AIMS Scope Statement. In summary:

- Organisation: all CBS activities in which AI systems are developed, provided, procured, integrated or used, at the locations The Hague, Heerlen and Bonaire (Caribbean Netherlands).

- AI systems: the six systems in the AI use-case portfolio (table 1) and any future AI system that meets the AI system definition in AIMS-00-02 Terms, Definitions and Abbreviations. New systems enter the scope through registration in AIMS-05-06 AI System Inventory.

- CBS roles: developer/provider, deployer and integrator, as assigned per system. CBS does not place AI systems on the market for third parties.

- Interfaces: the AIMS relies on, and does not duplicate, the information security management system (ISMS) based on BIO2/ISO/IEC 27001, privacy management under the GDPR/UAVG and statistical quality management (section 6.6).

Table 1 – AI use-case portfolio in scope

| ID | AI system | Technique | Stage | CBS role (provisional) |
|---|---|---|---|---|
| AI-001 | Automated coding of free-text survey answers to ISCO (occupation) and NACE (economic activity) | Supervised ML text classification | Production | Developer/provider and deployer |
| AI-002 | ML-based editing and imputation of survey and register data | Gradient boosting / ML imputation | Production | Developer/provider and deployer |
| AI-003 | Classification of web-scraped product data for the Consumer Price Index | ML classification | Production | Developer/provider and deployer |
| AI-004 | Internal generative AI assistant for staff (drafting, coding support) | Third-party LLM via API | Pilot | Deployer (supplier is provider) |
| AI-005 | Public-facing AI search/chat assistant for CBS website and StatLine | LLM with retrieval (RAG) | Planned | Deployer and integrator |
| AI-006 | Classification of aerial/satellite images for land-use statistics | Computer vision (deep learning) | Experimental | Developer |

Provisional EU AI Act classification: none of the systems is assumed to be high-risk; AI-004 and AI-005 carry transparency obligations under Article 50. Each classification is confirmed or corrected through the AI system impact assessment (AIMS-03-04 AI System Impact Assessment Procedure).

No ISO/IEC 42001 requirement in clauses 4 to 10 is excluded. All 38 Annex A controls are applicable; the justification is recorded in AIMS-03-03 Statement of Applicability.

# References

| Reference | Use in this manual |
|---|---|
| ISO/IEC 42001:2023 (adopted in Europe as EN ISO/IEC 42001:2026, technically identical) | Requirements implemented by the AIMS; clauses 4.4 and 5.1 in particular |
| ISO/IEC 22989 | AI concepts and terminology (via AIMS-00-02) |
| ISO/IEC 23894 and ISO 31000 | AI risk management guidance (via AIMS-03-01) |
| ISO/IEC 42005:2025 | AI system impact assessment guidance (via AIMS-03-04) |
| ISO 19011 and ISO/IEC 42006:2025 | Auditing management systems; requirements for bodies certifying AIMS |
| ISO/IEC 27001:2022 and BIO2 (version 1.3) | Information security management with which the AIMS is integrated |
| Regulation (EU) 2024/1689 (AI Act), as amended by the Digital Omnibus on AI | Legal obligations mapped in AIMS-12-01 |
| GDPR and UAVG; CBS Act; Regulation (EC) No 223/2009 (as amended by Regulation (EU) 2024/3018); European Statistics Code of Practice (2017 edition) | Legal and professional framework of CBS |
| Algorithm Framework (Algoritmekader), Algorithm Register, IAMA; Public Records Act; Whistleblower Protection Act | Dutch government framework for responsible algorithms, archiving and reporting |

# Terms and definitions

Terms, definitions and abbreviations are maintained in AIMS-00-02 Terms, Definitions and Abbreviations, which follows ISO/IEC 22989 and the AI Act definitions. Terms used with a specific meaning in this manual are: AIMS process (a set of related activities in table 4 with a named owner, inputs and outputs); implementing document (the procedure, standard or template that contains the detailed requirements for a clause or control); and record (documented information that provides evidence of an activity performed).

# Roles and responsibilities

The full description of AIMS roles, authorities and the RACI matrix is in AIMS-02-02 AI Governance Roles and Responsibilities. Table 2 summarises the roles as far as they relate to this manual.

Table 2 – AIMS roles (summary)

| Role | Responsibility in relation to the AIMS |
|---|---|
| Director-General (DG) | Ultimately accountable for the AIMS; signs the AI Policy; approves this manual; chairs the management review. |
| CBS Management Board | Top management collectively; sets strategic direction for AI, provides resources, takes management review decisions. |
| AI Governance Board (AIGB) | Chaired by a Management Board member; approves High risks, impact assessments and the Statement of Applicability; oversees AIMS performance between management reviews. |
| AIMS Manager | Runs the AIMS day to day; owns this manual, the SoA, the KPI framework and the management review procedure; reports to the AIGB. |
| AI System Owner | Business owner of one AI system; accountable for its risks, impact assessment, objectives and compliance throughout its life cycle. |
| AI Development Team | Builds, tests, deploys and maintains AI systems according to the life cycle procedures. |
| AI Risk and Ethics Officer | Second line: owns the risk and impact assessment methodology, challenges first-line assessments, advises the AIGB. |
| Data Protection Officer (DPO / FG) | Independent supervision of personal data processing; advises on DPIAs and on AI impact assessments involving personal data. |
| Chief Information Security Officer (CISO) | Owns the ISMS; ensures AI-specific security risks are covered by BIO2/ISO/IEC 27001 controls. |
| Head of Methodology | Statistical validity of AI-based methods; independent validation before AI outputs are used in official statistics. |
| Internal Audit function | Third line: independent internal audits of the AIMS (AIMS-10-02 Internal Audit Procedure and Programme). |
| Procurement | Applies AI procurement requirements to suppliers of AI systems, models and data. |
| Communications | External information about CBS use of AI, incident communication and Algorithm Register publication support. |

# The AI Management System

## Context of CBS

CBS is an autonomous administrative authority (ZBO) established under the CBS Act. It produces official statistics for the Netherlands and is part of the European Statistical System (ESS). Its responsible ministry is [Ministry of Economic Affairs – confirm] and its statutory oversight body is the Central Commission for Statistics (CCS). The values that shape the AIMS come from the European Statistics Code of Practice: professional independence, impartiality, statistical confidentiality, accuracy and reliability, and public trust.

For CBS, AI is primarily a production technology for statistics (coding, editing, imputation and classification), increasingly complemented by generative AI for staff and the public. The main AI-related issues are therefore the quality and reproducibility of statistics, the protection of confidential microdata, transparency towards the public and the dependency on external model suppliers. The full analysis of internal and external issues is in AIMS-01-01 Context Analysis and the needs of interested parties are in AIMS-01-02 Interested Parties Register.

## Document hierarchy

AIMS documentation has four levels. A document at a lower level may never contradict a document at a higher level; where it does, the higher-level document prevails and the conflict is treated as a document nonconformity under AIMS-11-01 Nonconformity and Corrective Action Procedure.

Table 3 – AIMS document hierarchy

| Level | Type | Purpose | Examples |
|---|---|---|---|
| 1 | Policy and manual | State intent, commitments and the overall design of the AIMS. Approved by the DG. | AIMS-02-01 AI Policy; AIMS-00-01 AIMS Manual; AIMS-02-03 Responsible AI Principles |
| 2 | Procedures and methodologies | Describe who does what, when and how; implement clauses and Annex A controls. Approved by the AIGB. | AIMS-03-01, AIMS-05-01 to AIMS-05-05, AIMS-06-01, AIMS-10-02, AIMS-11-01 |
| 3 | Standards, templates and checklists | Make procedures repeatable and evidence consistent. Approved by the document owner. | AIMS-03-05, AIMS-05-02, AIMS-06-02, AIMS-09-02 |
| 4 | Records and registers | Provide evidence that activities were performed. Controlled under AIMS-04-04 and the Public Records Act. | AIMS-03-02 risk register, AIMS-05-06 inventory, completed impact assessments, audit reports, management review minutes |

+------------------------------------------------+

Level 1   |  AI Policy  ·  AIMS Manual  ·  RAI Principles  |

+------------------------------------------------+

Level 2   |   Procedures and methodologies (clauses 6–10,  |

|   Annex A controls A.2–A.10)                   |

+------------------------------------------------+

Level 3   |   Standards · templates · checklists           |

+------------------------------------------------+

Level 4   |   Records · registers · evidence               |

+------------------------------------------------+

## AIMS processes and their interaction (clause 4.4)

CBS manages the AIMS as a set of fourteen processes grouped into governance, planning, life cycle, support and assurance processes. Table 4 defines each process; figure 1 shows how they interact in a Plan–Do–Check–Act cycle. Each process has an owner who is responsible for its design, performance indicators (AIMS-10-01 AIMS Monitoring and KPI Framework) and improvement.

Table 4 – AIMS process map

| ID | Process | Owner | Key inputs | Key outputs | Documents |
|---|---|---|---|---|---|
| Governance (Plan / Act) |  |  |  |  |  |
| P01 | Context and scope management | AIMS Manager | Strategy, legislation, CCS and ESS developments, stakeholder input | Context analysis, interested parties register, scope | AIMS-01-01, 01-02, 01-03 |
| P02 | Leadership, policy and governance | DG / AIGB chair | Context, management review decisions | AI Policy, principles, roles, AIGB decisions | AIMS-02-01, 02-02, 02-03 |
| Planning (Plan) |  |  |  |  |  |
| P03 | AI risk management | AI Risk and Ethics Officer | Inventory, context, incidents, audit findings | Risk register, treatment plan, SoA | AIMS-03-01, 03-02, 03-03 |
| P04 | AI system impact assessment | AI Risk and Ethics Officer | System description, intended use, DPIA | Approved impact assessment, AI Act classification | AIMS-03-04, 03-05 |
| P05 | Objectives and change planning | AIMS Manager | Policy, risks, review outputs | AI objectives, change plans | AIMS-03-06 |
| AI system life cycle (Do) |  |  |  |  |  |
| P06 | AI system development and change | AI System Owner | Approved business need, impact assessment | Requirements, design, validated model, release | AIMS-05-01 to 05-04, 05-06 |
| P07 | Data management for AI | AI System Owner (with data steward) | Source data, legal basis, quality criteria | Prepared, documented data sets with provenance | AIMS-06-01, 06-02 |
| P08 | Operation, monitoring and incident handling | AI System Owner | Released system, thresholds, logs | Monitoring reports, incidents, change requests | AIMS-05-05, 08-02 |
| P09 | Use of AI and human oversight | AI System Owner | Acceptable use rules, intended use | Oversight records, override data | AIMS-08-01, 08-02 |
| P10 | Third-party and supplier management | Procurement | Requirements checklist, contracts | Supplier assessments, contract clauses | AIMS-09-01, 09-02 |
| Support (Do) |  |  |  |  |  |
| P11 | Resources, competence and communication | AIMS Manager | Resource needs, training needs | Resource records, training records, communications | AIMS-04-01 to 04-03, 07-01, 07-02 |
| P12 | Documented information control | AIMS Manager | Draft documents and records | Controlled, archived documentation | AIMS-04-04 |
| Assurance and improvement (Check / Act) |  |  |  |  |  |
| P13 | Monitoring, internal audit and management review | AIMS Manager / Internal Audit function | KPIs, audit results, risk status | Performance reports, audit reports, review decisions | AIMS-10-01, 10-02, 10-03 |
| P14 | Nonconformity, corrective action and improvement | AIMS Manager | Findings, incidents, concerns, suggestions | Corrective actions, improvement register | AIMS-11-01, 11-02, 02-04 |

Figure 1 – Interaction of AIMS processes

PLAN                         DO                               CHECK                 ACT

+-----------------+   +-----------------------------+   +------------------+   +----------------+

| P01 Context     |   | P06 Develop/change -> P07   |   | P13 Monitoring   |   | P14 NC and     |

| P02 Leadership  |-->|     Data  -> release        |-->|     (KPIs)       |-->|  corrective    |

| P03 Risk        |   | P08 Operate/monitor/incident|   | P13 Internal     |   |  action        |

| P04 Impact ass. |   | P09 Use and human oversight |   |     audit        |   | P14 Continual  |

| P05 Objectives  |   | P10 Suppliers               |   | P13 Management   |   |  improvement   |

+-----------------+   +-----------------------------+   |     review       |   +----------------+

^              P11 Resources/competence/comms     +------------------+          |

|              P12 Documented information  (support all processes)              |

+---------------- review decisions, updated risks and objectives <--------------+

The main interactions are:

- Gate interactions. No AI system moves from design to development, or from validation to production, without a current impact assessment (P04) and an accepted risk level (P03). The lifecycle gates are defined in AIMS-05-01 AI System Lifecycle Procedure.

- Feedback from operation. Drift alerts, overrides, incidents and concerns from P08, P09 and AIMS-02-04 AI Concern Reporting Procedure feed the risk register (P03) and, when a threshold is breached, the corrective action process (P14).

- Assurance loop. KPIs (P13) are analysed quarterly; audit results and KPI trends are inputs to management review, whose decisions update the policy, objectives, risk appetite and resources (P02, P05, P11).

- Supplier loop. Changes announced or detected at suppliers of AI-004 and AI-005 (P10) trigger re-assessment of risks and, where relevant, re-validation (P06).

## Clause-by-clause overview (clauses 4 to 10)

Table 5 summarises, for each requirement of ISO/IEC 42001 clauses 4 to 10, how CBS meets it and which document implements it. Requirement summaries are paraphrased.

Table 5 – How CBS meets clauses 4 to 10

| Clause | Requirement (paraphrased) | How CBS meets it | Implementing document(s) |
|---|---|---|---|
| Clause 4 – Context of the organisation |  |  |  |
| 4.1 | Determine internal and external issues relevant to AI, including the roles CBS takes for each AI system | Annual context analysis using PESTLE and SWOT, including the CBS mandate, ESS obligations, AI Act and supplier landscape. CBS role recorded per system in the inventory. | AIMS-01-01 Context Analysis |
| 4.2 | Identify interested parties, their relevant requirements and which are addressed by the AIMS | Register of interested parties (respondents, data subjects, users of statistics, CCS, Eurostat, ministry, regulators, suppliers, staff and works council) with needs and how they are addressed. | AIMS-01-02 Interested Parties Register |
| 4.3 | Determine and document the boundaries and applicability of the AIMS | Scope statement covering all locations, all AI systems in the inventory and all CBS roles; no exclusions. | AIMS-01-03 AIMS Scope Statement |
| 4.4 | Establish, implement, maintain and improve the AIMS and its processes | This manual: fourteen defined processes with owners, inputs, outputs and interactions (tables 4 and 5). | AIMS-00-01 AIMS Manual |
| Clause 5 – Leadership |  |  |  |
| 5.1 | Top management demonstrates leadership and commitment | DG accountability, Management Board decisions, AIGB chaired by a Board member, resource allocation, management review (section 6.5). | AIMS-00-01; AIMS-02-02 AI Governance Roles and Responsibilities |
| 5.2 | Establish an AI policy appropriate to the purpose of the organisation | AI Policy signed by the DG, including commitments to applicable requirements and continual improvement; reviewed annually. | AIMS-02-01 AI Policy |
| 5.3 | Assign and communicate roles, responsibilities and authorities | Fixed AIMS roles with RACI; AIMS Manager reports AIMS performance to the AIGB and top management. | AIMS-02-02 AI Governance Roles and Responsibilities |
| Clause 6 – Planning |  |  |  |
| 6.1.1 | Determine risks and opportunities and plan actions | Risk methodology covering AIMS-level and system-level risks and opportunities; integrated in planning cycle. | AIMS-03-01, AIMS-03-02, AIMS-03-03 |
| 6.1.2 | Define and apply an AI risk assessment process | Likelihood × impact (5 × 5) on five impact dimensions; acceptance levels by role; risk criteria approved by the AIGB. | AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan |
| 6.1.3 | Define and apply a risk treatment process, compare controls with Annex A and produce a Statement of Applicability | Treatment plan with owners and dates; Annex A comparison and CBS-specific controls in the SoA approved by the AIGB. | AIMS-03-02; AIMS-03-03 Statement of Applicability |
| 6.1.4 | Define a process to assess consequences of AI systems for individuals, groups and society | Impact assessment procedure and template aligned with ISO/IEC 42005, combined with DPIA and IAMA where applicable. | AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-05 AI System Impact Assessment Template |
| 6.2 | Establish measurable AI objectives and plan how to achieve them | AI objectives with owners, targets and dates, linked to KPIs in AIMS-10-01. | AIMS-03-06 AI Objectives and Change Planning |
| 6.3 | Carry out changes to the AIMS in a planned manner | Change planning section of AIMS-03-06; impact of changes on risks and SoA assessed by the AIMS Manager. | AIMS-03-06 AI Objectives and Change Planning |
| Clause 7 – Support |  |  |  |
| 7.1 | Determine and provide resources | Resource documentation per AI system (data, tooling, computing, human resources) and AIMS budget in the annual plan. | AIMS-04-01 AI Resources Documentation |
| 7.2 | Ensure competence of persons affecting AI performance | Role-based competence profiles, training and evidence of competence. | AIMS-04-02 AI Competence and Literacy Programme |
| 7.3 | Ensure awareness of the policy, contribution and implications of nonconformity | AI literacy programme for all staff; awareness campaigns. | AIMS-04-02 AI Competence and Literacy Programme |
| 7.4 | Determine internal and external communication | Communication plan (what, when, with whom, how, who). | AIMS-04-03 AIMS Communication Plan |
| 7.5 | Create, update and control documented information | Document control procedure integrated with the CBS document management system and the Public Records Act. | AIMS-04-04 Control of Documented Information |
| Clause 8 – Operation |  |  |  |
| 8.1 | Plan, implement and control the processes needed, including externally provided processes | AI system life cycle procedure with stage gates; supplier controls for externally provided AI. | AIMS-05-01 AI System Lifecycle Procedure |
| 8.2 | Perform AI risk assessments at planned intervals and on significant change | At least annually per system and at each lifecycle gate or significant change. | AIMS-03-02 AI Risk Register and Treatment Plan |
| 8.3 | Implement the risk treatment plan and verify effectiveness | Treatment actions tracked in the register; effectiveness reviewed by the AI Risk and Ethics Officer. | AIMS-03-02 AI Risk Register and Treatment Plan |
| 8.4 | Perform AI system impact assessments at planned intervals and on significant change | Impact assessment before production and at least every two years or on significant change [align with Session 2 output]. | AIMS-03-04; AIMS-03-05 |
| Clause 9 – Performance evaluation |  |  |  |
| 9.1 | Determine what to monitor and measure, methods, timing and evaluation | KPI framework with 15 KPIs, quarterly reporting to the AIGB. | AIMS-10-01 AIMS Monitoring and KPI Framework |
| 9.2 | Conduct internal audits at planned intervals | Three-year risk-based audit programme aligned with ISO 19011; independent Internal Audit function. | AIMS-10-02 Internal Audit Procedure and Programme |
| 9.3 | Top management reviews the AIMS at planned intervals | Annual management review chaired by the DG (semi-annual in the first year). | AIMS-10-03 Management Review Procedure |
| Clause 10 – Improvement |  |  |  |
| 10.1 | Continually improve suitability, adequacy and effectiveness | Continual improvement register fed by reviews, audits, KPIs and suggestions. | AIMS-11-02 Continual Improvement Register |
| 10.2 | React to nonconformities, take corrective action and keep records | Nonconformity and corrective action procedure with root cause analysis and effectiveness checks. | AIMS-11-01 Nonconformity and Corrective Action Procedure |

## Leadership and commitment (clause 5.1)

Top management at CBS is the Director-General together with the CBS Management Board. They demonstrate leadership and commitment to the AIMS as follows:

Table 6 – Evidence of leadership and commitment

| Commitment | How it is demonstrated | Evidence |
|---|---|---|
| AI policy and objectives are established and compatible with the strategic direction of CBS | The DG signs the AI Policy; AI objectives are part of the CBS annual plan and the multi-year programme. | Signed policy; annual plan |
| AIMS requirements are integrated into CBS business processes | Lifecycle gates are embedded in the statistical production process and the change process for statistics; procurement uses the AI checklist. | Process descriptions; gate records |
| Resources are available | The Management Board allocates budget and staff for the AIMS Manager, AI Risk and Ethics Officer and training programme in the annual plan. | Budget decision; staffing plan |
| The importance of effective AI management is communicated | DG message at launch and annually; AI literacy programme; intranet page. | Communication records |
| The AIMS achieves its intended results | Quarterly KPI report to the AIGB; annual management review chaired by the DG. | AIGB minutes; review minutes |
| Persons are directed and supported to contribute | Roles assigned in AIMS-02-02; AI System Owners appointed in writing for each system. | Appointment letters |
| Continual improvement is promoted | Management review decisions are tracked to closure in the improvement register. | AIMS-11-02 entries |
| Other managers are supported in their areas of responsibility | Directors of statistical divisions act as or appoint AI System Owners and receive dashboard reporting for their systems. | Dashboard; appointments |

Governance structure. The AIGB is the delegated decision-making body for the AIMS. It is chaired by a Management Board member and includes, as standing members, the AIMS Manager (secretary), the AI Risk and Ethics Officer, the CISO, the DPO (advisory, to preserve independence), the Head of Methodology and a representative of the statistical divisions. It meets at least quarterly and ad hoc for High risks or S1/S2 incidents. Its terms of reference are part of AIMS-02-02 AI Governance Roles and Responsibilities.

Three lines. AI System Owners and AI Development Teams form the first line; the AI Risk and Ethics Officer, DPO, CISO and Head of Methodology form the second line; the Internal Audit function is the third line. The Head of Methodology performs independent validation of statistical methods, which complements but does not replace second-line risk oversight.

Professional independence. Decisions on the use of AI in the production of statistics, including the choice of methods and models, remain with CBS. No external party, including suppliers of AI models, can determine the methods used or the content of statistical outputs. The AIGB monitors this as part of the risk register (theme RT-06 in AIMS-03-03 Statement of Applicability).

## Integration with existing management systems

CBS does not build the AIMS as a separate silo. It uses the common high-level structure of ISO management system standards to share processes with the ISMS, privacy management and statistical quality management, and adds AI-specific elements only where needed. Table 7 summarises what is shared and what is AI-specific.

Table 7 – Shared and AI-specific elements

| Element | Shared with existing systems | AI-specific in the AIMS |
|---|---|---|
| Context and interested parties | CBS strategic analysis; stakeholder register of the quality framework | AI roles per system; AI Act status; supplier dependency on foundation models |
| Policy | Information security policy; privacy policy; quality declaration | AI Policy and Responsible AI Principles |
| Risk management | CBS risk management framework (ISO 31000-based); BIO2 risk assessments | AI risk scales on five impact dimensions; AI risk themes; impact assessment |
| Impact assessment | DPIA (GDPR Art. 35) led with the DPO | AI system impact assessment (individuals, groups, society); IAMA where relevant |
| Controls | BIO2/ISO/IEC 27001 Annex A for security of systems, logging, suppliers, access | ISO/IEC 42001 Annex A and CBS-specific controls (SoA) |
| Competence and awareness | Security and privacy awareness programme; HR learning platform | AI literacy programme and role-based AI competence profiles |
| Document control | CBS document management system and archiving rules | AIMS document register (section 8); model and data set versioning |
| Incidents | Security incident process (CERT/CSIRT), data breach process with DPO | AI incidents (e.g. harmful output, drift, model failure) with S1–S4 severity |
| Internal audit | Internal Audit function; combined audits where possible | AIMS audit criteria and AI-competent auditors |
| Management review | Can be combined with ISMS review in one meeting with separate agenda items | AIMS-specific inputs (impact assessments, AI incidents, AI Act changes) |
| Statistical quality | Quality guidelines, process quality reviews, ESS peer reviews | Validation of AI methods by the Head of Methodology; trend-break management |

### Information security (BIO2 and ISO/IEC 27001)

BIO2 version 1.3 is the baseline for information security at CBS. Since the Cyberbeveiligingswet (Cbw) entered into force on 15 August 2026, the relevant BIO2 government measures are mandatory for in-scope government entities [verify CBS status under the Cbw]. The AIMS relies on the ISMS for all generic security controls (access control, logging infrastructure, secure development, supplier security, cloud security, incident handling). AI-specific security risks – prompt injection, data poisoning, model extraction, leakage of confidential data through LLM prompts – are added to the ISMS risk assessment by the CISO and recorded under risk theme RT-12. The CISO is a standing member of the AIGB and the AIMS Manager participates in the ISMS management review.

### Privacy management (GDPR and UAVG)

Most CBS AI systems process personal data for statistical purposes (GDPR Art. 89 safeguards). The DPIA remains the legal instrument for personal data risks; the AI system impact assessment covers wider impacts (groups, society, public trust) and reuses the DPIA. Where both are required, they are prepared together and the DPO advises on both. The DPO keeps an independent position and is therefore an advisory member of the AIGB.

### Statistical quality management

CBS statistical quality management follows the European Statistics Code of Practice and the ESS Quality Assurance Framework. The AIMS adds AI-specific requirements to existing quality processes: independent validation of AI-based methods by the Head of Methodology, documentation of model versions used for each published statistic, statistical disclosure control on AI outputs and managed communication of trend breaks caused by model changes (CBS-specific controls in AIMS-03-03 Statement of Applicability). Findings from ESS peer reviews and quality audits that concern AI are inputs to the AIMS management review.

### Archiving

Records of the AIMS, including model versions, training data descriptions and validation reports for systems used in official statistics, are retained according to the CBS selection list under the Public Records Act [verify applicable Archives Act version and retention periods]. Retention is controlled through AIMS-04-04 Control of Documented Information.

## Annex A controls and the Statement of Applicability

CBS has compared its risk treatment with all 38 controls in Annex A of ISO/IEC 42001. All controls are applicable. Seven CBS-specific controls address risks that Annex A does not cover in sufficient depth for a national statistical institute. The applicability, justification, implementation status, owner and related risks of every control are recorded in AIMS-03-03 Statement of Applicability, which is approved by the AIGB and reviewed at least annually.

## Maintenance of this manual

The AIMS Manager reviews this manual at least annually, after each management review and whenever processes, roles, scope or the document structure change. Changes are approved by the DG on the recommendation of the AIGB and recorded in the document control table.

# Records

| Record | Owner | Retention |
|---|---|---|
| Approved versions of this manual and the document register | AIMS Manager | Per CBS selection list [verify] |
| AIGB agendas, minutes and decisions | AIMS Manager (secretary) | Per CBS selection list [verify] |
| Appointment letters of AI System Owners | AIMS Manager | Duration of appointment + [x] years |
| Process KPI reports | AIMS Manager | At least 3 years (one certification cycle) |

# Related documents

Table 8 is the master register of AIMS documents. Document IDs and titles are fixed; documents are numbered by folder.

Table 8 – AIMS document register

| Document ID | Title | Main clauses / controls | Level |
|---|---|---|---|
| AIMS-00-01 | AIMS Manual | 4.4, 5.1 | 1 |
| AIMS-00-02 | Terms, Definitions and Abbreviations | Terminology | 3 |
| AIMS-01-01 | Context Analysis | 4.1 | 2 |
| AIMS-01-02 | Interested Parties Register | 4.2 | 4 |
| AIMS-01-03 | AIMS Scope Statement | 4.3 | 2 |
| AIMS-02-01 | AI Policy | 5.2 | 1 |
| AIMS-02-02 | AI Governance Roles and Responsibilities | 5.1, 5.3 | 2 |
| AIMS-02-03 | Responsible AI Principles | A.6.1.2–A.6.1.3 | 1 |
| AIMS-02-04 | AI Concern Reporting Procedure | A.3.3 | 2 |
| AIMS-03-01 | AI Risk Management Methodology | 6.1.1, 6.1.2, 6.1.3 | 2 |
| AIMS-03-02 | AI Risk Register and Treatment Plan | 6.1.1, 6.1.2, 6.1.3, 8.2, 8.3 | 4 |
| AIMS-03-03 | Statement of Applicability | 6.1.1, 6.1.3 | 2 |
| AIMS-03-04 | AI System Impact Assessment Procedure | 6.1.4, 8.4 | 2 |
| AIMS-03-05 | AI System Impact Assessment Template | 6.1.4, 8.4 | 3 |
| AIMS-03-06 | AI Objectives and Change Planning | 6.2, 6.3 | 2 |
| AIMS-04-01 | AI Resources Documentation | 7.1 | 2 |
| AIMS-04-02 | AI Competence and Literacy Programme | 7.2, 7.3 | 2 |
| AIMS-04-03 | AIMS Communication Plan | 7.4 | 2 |
| AIMS-04-04 | Control of Documented Information | 7.5 | 2 |
| AIMS-05-01 | AI System Lifecycle Procedure | 8.1 | 2 |
| AIMS-05-02 | AI Requirements and Design Template | A.6.2.2–A.6.2.3, A.6.2.7 | 3 |
| AIMS-05-03 | AI Verification and Validation Procedure | A.6.2.4 | 2 |
| AIMS-05-04 | AI Deployment and Release Procedure | A.6.2.5 | 2 |
| AIMS-05-05 | AI Operation, Monitoring and Incident Procedure | A.6.2.6, A.6.2.8 | 2 |
| AIMS-05-06 | AI System Inventory | A.6.2.7 | 4 |
| AIMS-06-01 | Data Management for AI Procedure | A.7.2–A.7.6 | 2 |
| AIMS-06-02 | Data Quality and Provenance Standard | A.7.4, A.7.5 | 3 |
| AIMS-07-01 | AI Transparency Procedure | A.8.2, A.8.5 | 2 |
| AIMS-07-02 | AI Incident Communication and External Reporting | A.8.3, A.8.4 | 2 |
| AIMS-08-01 | AI Acceptable Use Policy | A.9.2–A.9.4 | 2 |
| AIMS-08-02 | Human Oversight Procedure | A.9.2–A.9.4 | 2 |
| AIMS-09-01 | AI Supplier and Customer Management Procedure | A.10.2–A.10.4 | 2 |
| AIMS-09-02 | AI Procurement Requirements Checklist | A.10.2–A.10.4 | 3 |
| AIMS-10-01 | AIMS Monitoring and KPI Framework | 9.1 | 2 |
| AIMS-10-02 | Internal Audit Procedure and Programme | 9.2 | 2 |
| AIMS-10-03 | Management Review Procedure | 9.3 | 2 |
| AIMS-11-01 | Nonconformity and Corrective Action Procedure | 10.2 | 2 |
| AIMS-11-02 | Continual Improvement Register | 10.1 | 4 |
| AIMS-12-01 | Regulatory Crosswalk | Regulatory mapping | 2 |
| AIMS-12-02 | Implementation Roadmap | Implementation | 2 |

# Open items and placeholders

| No. | Open item | To be resolved by |
|---|---|---|
| 1 | Responsible ministry: [Ministry of Economic Affairs – confirm]. | AIMS Manager |
| 2 | CBS status under the Cyberbeveiligingswet and applicable BIO2 measures [verify]. | CISO |
| 3 | Archives Act version, CBS selection list and retention periods for AI records [verify]. | AIMS Manager with records management |
| 4 | Composition and terms of reference of the AIGB to be aligned with AIMS-02-02 [align with Session 1 output]. | AIMS Manager |
| 5 | Impact assessment review interval (proposed: before production, every two years and on significant change) [align with Session 2 output]. | AI Risk and Ethics Officer |
| 6 | Existing certifications (e.g. ISO/IEC 27001) and staff numbers: [to be confirmed]. | CISO / HR |
