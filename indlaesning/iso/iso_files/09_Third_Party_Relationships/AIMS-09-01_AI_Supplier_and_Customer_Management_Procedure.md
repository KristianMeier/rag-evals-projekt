Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI Supplier and Customer Management Procedure

AIMS-09-01

| Field | Value |
|---|---|
| Document ID | AIMS-09-01 |
| Title | AI Supplier and Customer Management Procedure |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.10.2, A.10.3, A.10.4; clause 8.1 (externally provided processes) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose

This procedure ensures that responsibilities for AI are clearly divided between Statistics Netherlands (CBS), its suppliers and its customers across the AI system lifecycle, that suppliers of AI systems, components, data and services meet CBS requirements, and that customers of CBS outputs produced with AI receive what they need to use them responsibly. It implements Annex A controls A.10.2 (allocating responsibilities), A.10.3 (suppliers) and A.10.4 (customers) of ISO/IEC 42001 and supports control of externally provided processes under clause 8.1.

# 2  Scope

The procedure covers all external parties that supply or receive AI-related products and services within the AIMS scope (AIMS-01-03 AIMS Scope Statement):

- Suppliers of AI models, AI services and APIs, cloud ML platforms, data used for AI, and external development or consultancy services;

- Customers: users of statistics and services produced with AI (AI-001 to AI-003 outputs, AI-005 users), and partners who receive AI components or methods from CBS (e.g. other NSIs in ESS cooperation).

It applies from the moment a need is identified until exit and data return. It complements, and does not replace, the CBS procurement process, public procurement law (Aanbestedingswet 2012), the Dutch government purchasing conditions and information security supplier management under BIO2.

# 3  References

| Reference | Relevance |
|---|---|
| ISO/IEC 42001:2023 Annex A.10.2–A.10.4; clause 8.1 | Third-party and customer relationships; externally provided processes |
| Regulation (EU) 2024/1689 (AI Act), as amended by Regulation (EU) 2026/1744 | Art. 3 roles; Art. 25 responsibilities along the value chain; Art. 26 deployer obligations; Art. 50 transparency; Art. 53 information from general-purpose AI model providers |
| GDPR Art. 28 and Chapter V; UAVG | Processor agreements; international transfers |
| CBS Act; Regulation (EC) No 223/2009 | Statistical confidentiality; professional independence |
| BIO2 version 1.3; Cyberbeveiligingswet (in force since 15 August 2026) | Supplier security and supply-chain measures [verify CBS scope under the Cbw] |
| ARBIT-2022 (IT contracts), ARVODI-2025 (services), ARIV-2026 (general purchasing) | Dutch central government terms and conditions [verify which apply to CBS as a ZBO] |
| EU model contractual clauses for AI procurement (MCC-AI), version of February 2025 (high-risk and light versions) | Contract clauses for AI procurement by public organisations |
| Government-wide position on the use of generative AI (April 2025) | Risk analysis before use; no use under consumer terms; preference for open-source and EU solutions |

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Provider, deployer, general-purpose AI model and substantial modification have the meaning given in the AI Act. Customer means any party that uses an AI-supported output or service of CBS.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Defines requirements for the AI product or service; accountable for supplier performance of his or her system; ensures customers receive required information. |
| Procurement | Runs procurement procedures; applies AIMS-09-02 AI Procurement Requirements Checklist; includes AI clauses in contracts; maintains the supplier file. |
| AIMS Manager | Owns this procedure; maintains the list of AI suppliers and their category; reports supplier performance to the AIGB. |
| AI Risk and Ethics Officer | Assesses supplier-related AI risks; reviews AI Act role allocation. |
| CISO | Assesses security of suppliers and location of processing; links to BIO2 supplier management. |
| DPO | Advises on processor agreements, transfers and DPIA aspects. |
| [Legal Affairs] | Reviews contract terms, liability and IP [confirm unit]. |
| Communications | Ensures information for public customers (e.g. AI-005 users) is clear and accessible. |
| AIGB | Approves engagement of Category A suppliers and decisions on residual High supplier risks. |

# 6  Procedure

## 6.1  Allocation of responsibilities across the lifecycle (A.10.2)

For each AI system, the AI System Owner records in AIMS-05-06 AI System Inventory who is responsible for each lifecycle activity. The default allocation is shown below; deviations are agreed in the contract.

Table 6-1  Default allocation of responsibilities

| Lifecycle activity | In-house systems (AI-001, AI-002, AI-003, AI-006) | Supplier-provided LLM service (AI-004) | Integrated system with third-party model (AI-005) | Customer / user of output |
|---|---|---|---|---|
| Requirements and intended purpose | CBS (AI System Owner) | CBS defines permitted use; supplier defines model capabilities and limits | CBS | Informs CBS of needs (user consultation) |
| Data for training | CBS (AI Development Team) | Supplier (pre-training); CBS data never used for training | Supplier (model); CBS (retrieval content = published statistics only) | – |
| Model development and documentation | CBS | Supplier (model card, GPAI information under Art. 53) | Supplier (model); CBS (prompting, retrieval, guardrails, integration) | – |
| Verification and validation | CBS; independent validation by Head of Methodology | Supplier (model); CBS (fitness for CBS use cases) | CBS end-to-end, including red-teaming | – |
| Deployment and infrastructure | CBS (or cloud ML platform under CBS control) | Supplier hosts; CBS manages access and configuration | CBS hosts application; supplier hosts model API | – |
| Operation, monitoring and logs | CBS | Supplier (service availability, abuse monitoring); CBS (usage, incidents) | CBS (answer quality, abuse); supplier (model availability) | Reports errors via feedback channel |
| Incident handling and notification | CBS | Supplier notifies CBS within agreed time; CBS handles internally | Both; CBS leads communication | Receives corrections |
| Model change and versioning | CBS | Supplier notifies in advance; CBS re-validates | Supplier notifies; CBS re-validates before switching | Informed of method changes |
| AI Act role | CBS provider and deployer | Supplier provider (GPAI and system); CBS deployer | CBS deployer and integrator; provider if Art. 25 conditions are met | Not an AI Act operator |
| Retirement and exit | CBS | Supplier deletes CBS data and confirms; CBS exports its configurations | Both | Informed of discontinuation |

### 6.1.1  AI Act value-chain obligations

- CBS is provider of AI systems it develops and puts into service under its own name (AI-001, AI-002, AI-003, AI-006). As none is currently classified high-risk, provider obligations are limited mainly to transparency where applicable; this is confirmed in each impact assessment (AIMS-03-04 AI System Impact Assessment Procedure).

- CBS is deployer of AI-004 and AI-005 and must follow the instructions for use, ensure human oversight and inform people interacting with AI-005 that they deal with an AI system (Art. 50(1)) and label AI-generated text published on matters of public interest unless human-reviewed under editorial responsibility (Art. 50(4)).

- CBS may become a provider under Art. 25 if it puts its name or trademark on a high-risk system, makes a substantial modification to a high-risk system, or modifies the intended purpose of a system so that it becomes high-risk. Before any such step for AI-005 or a future system, the AI Risk and Ethics Officer performs a role assessment and updates the impact assessment.

- Where CBS uses a general-purpose AI model, it obtains from the provider the technical documentation and information needed to understand capabilities and limitations and to comply with its own obligations.

## 6.2  Supplier categories

Table 6-2  Supplier categories

| Cat. | Supplier type | Examples at CBS | Key concerns | Level of due diligence |
|---|---|---|---|---|
| A | LLM and AI service providers (API or SaaS) | LLM provider for AI-004 and AI-005 [supplier to be confirmed] | Confidentiality, training on CBS data, location of processing, model changes, lock-in, GPAI documentation | Full: checklist AIMS-09-02 all sections; IAIA; AIGB approval |
| B | Cloud ML platforms and infrastructure | [Cloud platform for model training/hosting, if used] | Security, data location, access by provider, foreign law exposure, exit | Full security assessment (CISO); checklist sections on security, location and exit |
| C | Data providers for AI | Retailer websites and data feeds for AI-003; aerial and satellite imagery providers for AI-006 | Lawfulness of acquisition, licence terms, quality and provenance, continuity | Data acquisition assessment under AIMS-06-01; licence review |
| D | External developers and consultants | Contracted data scientists; methodology consultants | Competence, access to microdata, confidentiality declarations, IP and documentation | Screening, confidentiality declaration (CBS Act), secure workplace, deliverable requirements |
| E | Open-source and pre-trained components | ML libraries, pre-trained vision models for AI-006 | Supply-chain security, licences, provenance | Approved component list; vulnerability scanning; licence check |

## 6.3  Due diligence and selection

Before a supplier is selected, the AI System Owner and Procurement carry out due diligence proportionate to the category:

- Need and screening – describe the need and run the impact screening of AIMS-03-04 AI System Impact Assessment Procedure. For Category A and B, confirm that no in-house or EU/open-source alternative better meets the need, in line with the government-wide position on generative AI.

- Requirements – select the applicable requirements from AIMS-09-02 AI Procurement Requirements Checklist and include them in the tender documents or request for quotation.

- Assessment – evaluate supplier responses and evidence: documentation (model cards, system cards, GPAI technical documentation), certifications (ISO/IEC 42001, ISO/IEC 27001, SOC 2), data processing terms, sub-processor lists, location of processing, bias and robustness test results, incident history and financial stability.

- Risk assessment – record supplier-related risks in AIMS-03-02 AI Risk Register and Treatment Plan (e.g. R-014, R-016) and agree treatment.

- Selection criteria – award criteria include, besides price and functionality: confidentiality and data protection guarantees, transparency and documentation quality, location of processing in the EU/EEA, auditability, sustainability (energy use reporting) and exit options. Knock-out criteria: any use of CBS data for training without explicit written consent, no possibility of EU processing for confidential data, refusal of audit or information rights.

- Approval – Category A suppliers are approved by the AIGB; others by the AI System Owner with Procurement.

## 6.4  Contract requirements

Contracts for AI products and services include, as a minimum, the requirements marked mandatory in AIMS-09-02 AI Procurement Requirements Checklist. CBS uses the applicable government terms and conditions [ARBIT-2022 / ARVODI-2025 – verify applicability to CBS] supplemented with AI-specific clauses based on the EU model contractual clauses for AI procurement (MCC-AI, light version for non-high-risk systems; high-risk version if a system is classified high-risk). Core clauses cover: permitted use and no training on CBS data; confidentiality under the CBS Act; processor agreement and transfers; location of processing; security in line with BIO2; transparency and documentation; model change notification; incident notification; audit rights; bias and quality testing; intellectual property and ownership of outputs; exit and data return.

## 6.5  Onboarding

- Register the supplier in the AI supplier list with category, AI systems concerned, contract reference and review date.

- Configure access with least privilege; for Category D, sign confidentiality declarations and provide a secure CBS workplace; no microdata leaves the CBS environment.

- Agree contact points for incidents and model changes; test the notification route.

- Record the supplier and responsibilities in AIMS-05-06 AI System Inventory.

## 6.6  Performance monitoring and review

| Category | Monitoring | Formal review |
|---|---|---|
| A | Monthly service and quality metrics; model version tracking; review of change notifications; usage and incident reports | Every 6 months by AI System Owner and Procurement; annual report to AIGB |
| B | Availability and security reports; certification status | Annually, with CISO |
| C | Data quality indicators and drift (e.g. AI-003 scraper health checks); licence compliance | Annually or on change of source |
| D | Deliverable acceptance against AIMS-05-02 and AIMS-05-03 requirements | At end of each assignment |
| E | Vulnerability alerts; licence changes | Continuous via component list |

Unsatisfactory performance leads to corrective action with the supplier, an update of the risk register and, if needed, a nonconformity under AIMS-11-01 Nonconformity and Corrective Action Procedure.

## 6.7  Exit and data return

Every AI contract has an exit plan agreed before go-live. At termination the supplier returns or deletes all CBS data, including prompts, logs, fine-tuning data and embeddings, and provides written confirmation of deletion. CBS keeps the ability to export configurations, prompts, evaluation sets and documentation. For AI-004 and AI-005, the abstraction layer in the CBS architecture allows switching to an alternative model; switching requires re-validation (AIMS-05-03 AI Verification and Validation Procedure) and an update of the impact assessment.

## 6.8  Data sovereignty and location

- Confidential statistical microdata and personal data are processed only within the EU/EEA, in environments where CBS controls access, and never by consumer-grade AI services.

- For Category A and B suppliers, the CISO and DPO assess exposure to foreign legislation that could compel access to data, and the residual risk is recorded in AIMS-03-02 AI Risk Register and Treatment Plan.

- Preference is given to EU-based and open-source solutions where they meet requirements, consistent with the government-wide position on generative AI.

## 6.9  Customers (A.10.4)

CBS customers do not buy AI systems; they use statistics and services that are produced with the help of AI. CBS makes sure that their needs and expectations are met and that they can use the outputs responsibly.

| Customer group | AI involved | What CBS provides |
|---|---|---|
| Users of official statistics (government, researchers, media, public) | AI-001, AI-002, AI-003 (and AI-006 if it reaches production) | Methodology descriptions mentioning the use of AI; quality indicators; release notes and bridging information for method changes; Algorithm Register entries; correction policy |
| Eurostat and ESS partners | AI-001 to AI-003 | Quality reports and metadata in line with ESS standards; notification of method changes affecting comparability |
| Researchers using CBS microdata services | Coded or imputed variables from AI-001, AI-002 | Flags indicating automatically coded or imputed values; documentation of accuracy |
| Users of the public AI assistant | AI-005 | Clear notice that they interact with AI; source links to StatLine tables; scope and limitations; feedback and complaint channel; privacy notice |
| CBS staff as internal customers | AI-004 | Acceptable use rules (AIMS-08-01); training; support and reporting route |

Customer feedback and complaints about AI-supported outputs are handled through the CBS information service and, where relevant, as incidents (AIMS-05-05 AI Operation, Monitoring and Incident Procedure) or concerns (AIMS-02-04 AI Concern Reporting Procedure). Requirements of customers are reviewed in AIMS-01-02 Interested Parties Register.

# 7  Records

- AI supplier list with categories and review dates (AIMS Manager).

- Due diligence files, completed checklists (AIMS-09-02), approvals (Procurement).

- Contracts and processor agreements (Procurement / DPO).

- Supplier reviews and corrective actions (AI System Owner).

- Exit and deletion confirmations (Procurement).

Retention: contract duration plus [7] years, or as required by the CBS selection list [verify].

# 8  Related documents

AIMS-01-02 Interested Parties Register; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory; AIMS-06-01 Data Management for AI Procedure; AIMS-07-01 AI Transparency Procedure; AIMS-08-01 AI Acceptable Use Policy; AIMS-09-02 AI Procurement Requirements Checklist; AIMS-11-01 Nonconformity and Corrective Action Procedure; AIMS-12-01 Regulatory Crosswalk.

## Open items

- Confirm which government terms (ARBIT-2022, ARVODI-2025, ARIV-2026) CBS applies as a ZBO.

- Confirm the current LLM supplier for AI-004 and the planned supplier for AI-005, and the cloud platform (if any).

- Confirm whether CBS is in scope of the Cyberbeveiligingswet and therefore bound to BIO2 measures by law.

- Confirm the existence of a [Legal Affairs] unit.
