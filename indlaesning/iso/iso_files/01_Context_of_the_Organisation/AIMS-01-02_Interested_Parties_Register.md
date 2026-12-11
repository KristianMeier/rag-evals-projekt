Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-01-02 Interested Parties Register

| Document ID | AIMS-01-02 |
|---|---|
| Title | Interested Parties Register |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 4.2 (needs and expectations of interested parties); input to 4.3 and 6.1 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This register identifies the interested parties that are relevant to the CBS AI management system (AIMS), their needs and expectations, which of these CBS adopts as AIMS requirements, and where each requirement is addressed. It implements clause 4.2 of ISO/IEC 42001:2023 and is an input to the scope in AIMS-01-03 AIMS Scope Statement and to risk and impact assessment.

# 2 Scope

The register covers interested parties for all AI systems AI-001 to AI-006 and for the AIMS as a management system. It does not replace stakeholder analysis for individual systems; system-specific affected groups are identified in each impact assessment under AIMS-03-04 AI System Impact Assessment Procedure.

# 3 References

- ISO/IEC 42001:2023 clause 4.2; Annex A controls A.8.3 and A.8.5 (information for interested parties) and A.5.4–A.5.5 (impacts on individuals and society).

- ISO/IEC 22989 (AI stakeholder roles); ISO/IEC 42005 (identification of affected interested parties).

# 4 Terms

Terms and abbreviations are defined in AIMS-00-02 Terms, Definitions and Abbreviations. "Requirement" in this register means a need or expectation that CBS has decided to meet through the AIMS; it may come from law, contract, policy or voluntary commitment.

# 5 Roles and responsibilities

| Role | Responsibility |
|---|---|
| AIMS Manager | Maintains the register, coordinates input and the annual review, and checks that every requirement has an owner and a document reference. |
| Party owners (column "Owner") | Keep contact with the interested party, monitor changes in its expectations, and report changes to the AIMS Manager. |
| Communications | Uses the register to plan AIMS communication in AIMS-04-03 AIMS Communication Plan and external information in AIMS-07-01 AI Transparency Procedure. |
| AI Risk and Ethics Officer | Checks that requirements related to individuals, groups and society are reflected in impact assessments. |
| AI Governance Board (AIGB) | Approves the register and decides on requirements CBS adopts voluntarily. |

# 6 Interested parties register

## 6.1 Method

Interested parties were identified from the context analysis in AIMS-01-01 Context Analysis, the CBS Act and European statistics framework, existing stakeholder lists of the privacy, information security and quality functions, and the AI-001 to AI-006 use cases. For each party, CBS rates influence on the AIMS and interest in CBS AI use as High, Medium or Low. Parties rated High on either dimension are actively consulted; others are informed or monitored. The column "Becomes AIMS requirement?" states Yes when CBS adopts the expectation as a requirement, Partly when it adopts part of it, and No – monitored when the expectation is noted but not adopted, with a reason.

| ID | Interested party | Influence | Interest | Engagement |
|---|---|---|---|---|
| IP-01 | Residents and respondents (persons) | Medium | High | Consult (via panels and research), inform |
| IP-02 | Businesses as respondents | Medium | Medium | Inform; consult via business associations |
| IP-03 | Users of statistics – policy makers and planning bureaus | High | High | Consult |
| IP-04 | Users of statistics – researchers (including remote access) | Medium | High | Consult |
| IP-05 | Users of statistics – media and the general public | High | Medium | Inform; monitor |
| IP-06 | Ministry of Economic Affairs | High | Medium | Inform; consult on budget and strategy |
| IP-07 | Central Commission for Statistics (CCS) | High | High | Consult; report |
| IP-08 | Parliament (House of Representatives and Senate) | High | Medium | Inform (annual report, questions) |
| IP-09 | Dutch Data Protection Authority (AP) | High | High | Comply; consult where required |
| IP-10 | Eurostat and the European Statistical System | High | High | Consult; cooperate |
| IP-11 | Netherlands Court of Audit (Algemene Rekenkamer) | High | Medium | Comply; inform |
| IP-12 | Other authorities (RDI, Dutch Whistleblowers Authority, Netherlands Institute for Human Rights) | Medium | Low | Monitor; comply |
| IP-13 | Ministry of the Interior and Kingdom Relations (BZK) – government-wide digital policy | Medium | Medium | Monitor; comply |
| IP-14 | Register data providers (public bodies supplying administrative data) | High | Medium | Consult |
| IP-15 | CBS staff | Medium | High | Consult; train |
| IP-16 | Works Council (OR) | High | High | Consult; formal advice/consent where required |
| IP-17 | AI and cloud suppliers | Medium | Medium | Contract; manage |
| IP-18 | Owners of websites used for web scraping | Low | Medium | Inform; monitor |
| IP-19 | Academic and research partners (universities, ESS and UNECE networks) | Medium | Medium | Cooperate |
| IP-20 | Society and the environment (climate change) | Low | Medium | Report; monitor |
| IP-21 | Certification body (if CBS seeks ISO/IEC 42001 certification) | Medium | Low | Audit |

## 6.2 Register – society, respondents and users

| ID | Interested party | Needs and expectations | Becomes AIMS requirement? | How addressed | Owner |
|---|---|---|---|---|---|
| IP-01 | Residents and respondents | Their personal data are used only for statistics and kept confidential; AI does not make decisions about them; fair treatment of groups (no systematic misclassification of, for example, non-native speakers in free-text coding); ability to know that CBS uses AI. | Yes: statistical confidentiality; purpose limitation; fairness testing of AI-001 and AI-002 across relevant groups; public information on AI use. | AIMS-02-03, AIMS-03-04, AIMS-05-03, AIMS-06-01, AIMS-07-01 | AI System Owner (per system); DPO |
| IP-02 | Businesses as respondents | Confidentiality of business data; correct classification of economic activity (NACE) affecting their inclusion in statistics; limited response burden. | Yes: confidentiality; validated NACE coding accuracy with human review of low-confidence cases. No – monitored: burden reduction (handled by survey programme). | AIMS-05-03, AIMS-08-02, AIMS-06-02 | AI System Owner AI-001 |
| IP-03 | Policy makers and planning bureaus | Accurate, timely, consistent statistics; methodological changes (including AI) announced and explained; no breaks in series without notice. | Yes: impact on statistical quality assessed before release; change of method communicated with release notes. | AIMS-03-04, AIMS-05-04, AIMS-07-01 | Head of Methodology |
| IP-04 | Researchers | Documentation of how AI-coded or AI-imputed variables were produced; quality indicators; continued access to microdata; clarity on rules for AI use with CBS microdata. | Yes: documentation of AI-derived variables in metadata; rules for AI training on microdata in remote access. | AIMS-05-02, AIMS-06-01, AIMS-07-01 | AIMS Manager with Head of Methodology |
| IP-05 | Media and the general public | Trust that CBS figures are independent and correct; clear disclosure when AI is used, in particular in the public assistant (AI-005); no fabricated figures attributed to CBS. | Yes: Art. 50 transparency for AI-005 and AI-generated content; correct-source answers with links to StatLine; incident communication. | AIMS-07-01, AIMS-07-02, AIMS-08-02 | Communications; AI System Owner AI-005 |
| IP-20 | Society and the environment (climate change) | Energy and resource use of AI is proportionate to its benefit; CBS contributes reliable environmental statistics. | Partly: energy and compute information recorded for AI systems; proportionality considered in model choice. Emission targets remain under CBS sustainability policy. | AIMS-02-03, AIMS-04-01, AIMS-05-02, AIMS-09-02 | AIMS Manager |

## 6.3 Register – governance, oversight and supervisory bodies

| ID | Interested party | Needs and expectations | Becomes AIMS requirement? | How addressed | Owner |
|---|---|---|---|---|---|
| IP-06 | Ministry of Economic Affairs | Efficient use of the budget contribution; compliance with law; no political risk from AI incidents; respect for CBS independence. | Partly: reporting on AIMS status through the annual report. Independence is protected by the CBS Act, not negotiable. | AIMS-10-03, AIMS-04-03 | DG |
| IP-07 | Central Commission for Statistics (CCS) | AI use does not threaten independence, quality, relevance or continuity of the statistical programme; information on significant methodological changes. | Yes: AIGB reports annually to the CCS on AI use and significant AI-related method changes. | AIMS-02-02, AIMS-10-03 | DG; AIMS Manager |
| IP-08 | Parliament | Accountability for government use of algorithms; answers to parliamentary questions; registration in the Algorithm Register. | Yes: registration of relevant AI systems in the Algorithm Register; ability to report on AI use at short notice. | AIMS-05-06, AIMS-07-01 | AIMS Manager |
| IP-09 | Dutch Data Protection Authority (AP) | Compliance with GDPR/UAVG (lawful basis, DPIA, data minimisation, security); coordinating algorithm supervisor; proposed market surveillance authority under the Dutch AI Act implementation act [verify status]; cooperation and incident notification. | Yes: DPIA integrated in impact assessment; data breach and AI incident notification paths; prior consultation where required; readiness for AI Act supervision. | AIMS-03-04, AIMS-07-02, AIMS-12-01 | DPO |
| IP-10 | Eurostat and the ESS | Compliance with Regulation 223/2009 and the Code of Practice; transparent methods for European statistics; sharing of AI methods; readiness for peer review. | Yes: Code of Practice principles embedded in AIMS-02-03; methodological documentation of AI-001 to AI-003 available for ESS peer review. | AIMS-02-03, AIMS-05-02, AIMS-12-01 | Head of Methodology |
| IP-11 | Netherlands Court of Audit | Sound control of algorithms used by government (governance, privacy, data quality, IT controls, ethics); audit evidence. | Yes: AIMS records retained and available; Court of Audit algorithm audit framework mapped in the regulatory crosswalk. | AIMS-12-01, AIMS-10-02, AIMS-04-04 | Internal Audit function |
| IP-12 | Other authorities (RDI, Dutch Whistleblowers Authority, Netherlands Institute for Human Rights) | Compliance within their remit: AI Act coordination (RDI), whistleblower protection, non-discrimination. | Yes: whistleblower protection in concern reporting; non-discrimination in fairness assessment. No – monitored: RDI guidance. | AIMS-02-04, AIMS-03-04 | AI Risk and Ethics Officer |
| IP-13 | Ministry of the Interior and Kingdom Relations (BZK) | Application of government-wide frameworks: Algorithm Register, Algorithm Framework, BIO2, government position on generative AI. | Yes: these frameworks are applied as requirements. | AIMS-12-01, AIMS-08-01 | AIMS Manager; CISO |
| IP-21 | Certification body | Conforming AIMS with objective evidence; clear scope; access to records and staff. | Yes (if certification is pursued): certifiable scope; internal audit and management review records. | AIMS-01-03, AIMS-10-02, AIMS-10-03 | AIMS Manager |

## 6.4 Register – internal parties, data providers, suppliers and partners

| ID | Interested party | Needs and expectations | Becomes AIMS requirement? | How addressed | Owner |
|---|---|---|---|---|---|
| IP-14 | Register data providers | Data supplied to CBS are used only for statistical purposes and kept confidential; no reverse feedback of individual results; informed about new uses that change risk. | Yes: purpose limitation and confidentiality of register data in AI development; data use agreements respected. | AIMS-06-01, AIMS-06-02 | AI System Owner (per system) |
| IP-15 | CBS staff | Clear rules for using AI tools; training; safe channel to raise concerns; understanding of how AI changes their work; no undue monitoring of their own work through AI. | Yes: acceptable use policy; AI literacy programme; concern reporting with protection against retaliation. | AIMS-08-01, AIMS-04-02, AIMS-02-04 | AIMS Manager; line managers |
| IP-16 | Works Council (OR) | Consultation on introduction of AI systems that affect working methods, staff monitoring or jobs (Works Councils Act); information on AI-004 and AI-005 [verify which decisions require consent]. | Yes: OR consulted before production use of workplace AI and on the acceptable use policy. | AIMS-04-03, AIMS-08-01 | DG |
| IP-17 | AI and cloud suppliers | Clear requirements and contracts; information on intended use; predictable acceptance and payment. | Partly: CBS defines requirements and allocates responsibilities. CBS expects from suppliers: no training on CBS data, notice of model changes, EU data location where required, AI Act provider documentation. | AIMS-09-01, AIMS-09-02 | Procurement |
| IP-18 | Owners of websites used for web scraping | Respect for terms of use and technical limits; no excessive load on their servers; correct representation of their products. | Partly: CBS web scraping code of conduct and load limits applied for AI-003 input data [confirm existing code]. | AIMS-06-01 | AI System Owner AI-003 |
| IP-19 | Academic and research partners | Collaboration on methods; access to data under strict conditions; co-publication. | Partly: collaboration agreements address data, model ownership and confidentiality. | AIMS-09-01, AIMS-06-01 | Head of Methodology |

## 6.5 Climate change and other cross-cutting expectations

In line with the determination in AIMS-01-01 Context Analysis, climate change is a relevant issue. The interested parties most concerned are society (IP-20), the Ministry of Economic Affairs and BZK as government policy owners (IP-06, IP-13), and staff (IP-15). Their expectations are met through proportionate model choice and transparency on compute use, not through separate climate targets in the AIMS. CBS will reconsider this if AI compute becomes a material share of CBS energy use.

Three expectations recur across many parties and are therefore treated as AIMS-wide requirements: (1) statistical confidentiality is never compromised by AI; (2) CBS is open about where and how it uses AI; and (3) AI does not affect the independence or impartiality of official statistics. These are reflected in the AI Policy AIMS-02-01 AI Policy and the principles in AIMS-02-03 Responsible AI Principles.

## 6.6 Review

The AIMS Manager reviews the register at least annually, together with AIMS-01-01 Context Analysis, and when a new AI system is proposed, a relevant law or framework changes, or a party raises a new expectation (for example through a complaint, parliamentary question or supervisory letter). Changes are approved by the AIGB.

# 7 Records

- Approved versions of this register.

- Evidence of consultation (for example OR advice, CCS minutes, supervisory correspondence).

- Review minutes.

# 8 Related documents

AIMS-01-01 Context Analysis; AIMS-01-03 AIMS Scope Statement; AIMS-02-01 AI Policy; AIMS-02-03 Responsible AI Principles; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-04-03 AIMS Communication Plan; AIMS-07-01 AI Transparency Procedure; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-12-01 Regulatory Crosswalk.
