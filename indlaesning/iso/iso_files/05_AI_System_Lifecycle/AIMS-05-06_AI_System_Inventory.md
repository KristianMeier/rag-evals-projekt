Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-06

AI System Inventory

| Title | AI System Inventory |
|---|---|
| Document ID | AIMS-05-06 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A control A.6.2.7 (with AIMS-05-02); supports clauses 4.3, 6.1 and 8.1 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose and scope

This inventory is the single authoritative register of AI systems within the scope of the CBS AIMS (AIMS-01-03 AIMS Scope Statement). It gives the AIGB, auditors and the AIMS Manager an overview of what AI CBS develops and uses, in which lifecycle stage, with which role, classification, owner and governance status. It supports A.6.2.7 by pointing to the technical documentation of each system (AIMS-05-02 AI Requirements and Design Template) and is the basis for the Algorithm Register publications and for the Statement of Applicability (AIMS-03-03).

The inventory covers AI systems that CBS develops, deploys or integrates, including AI functions inside purchased software and AI services used by staff for work. It excludes purely rule-based algorithms, which are recorded in the CBS algorithm overview [confirm] and cross-referenced where relevant.

# References, terms and roles

References: ISO/IEC 42001:2023 A.6.2.7 and clause 8.1; EU AI Act Art. 3(1) definition of an AI system, Art. 6 and Annex III (high-risk), Art. 50 (transparency), Art. 49 and the simplified registration of systems assessed under Art. 6(3) as amended by Regulation (EU) 2026/1744; Dutch Algorithm Register guidance and Algoritmekader. Terms: AIMS-00-02 Terms, Definitions and Abbreviations.

| Role | Responsibilities for the inventory |
|---|---|
| AIMS Manager | Owns and maintains the inventory; runs the detection activities in section 4.3; reports completeness to the AIGB twice a year. |
| AI System Owner | Keeps the entry for their system correct; confirms it at each gate and at least annually. |
| AI Risk and Ethics Officer | Confirms provisional AI Act classification and risk rating fields from AIMS-03-04 and AIMS-03-02. |
| Procurement | Reports any purchase with AI functionality (AIMS-09-02 AI Procurement Requirements Checklist). |
| CISO / IT | Reports AI services detected in network and software asset monitoring. |
| AIGB | Approves this document; reviews the inventory summary in each meeting. |

# Inventory

Status as at 10 December 2026. The inventory is maintained as a controlled register [confirm tool, e.g. GRC tool or CMDB extension]; the tables below are the authoritative snapshot for this version. Fields marked [ ] are to be completed by the AI System Owner.

## Inventory fields

Each entry contains the fields below. The register in section 3.2 shows the current entries.

| Field | Definition | Source |
|---|---|---|
| ID | Unique AI-nnn identifier; never reused. | AIMS Manager |
| Purpose and intended use | Short statement matching AIMS-05-02 Part B. | AI System Owner |
| Technique | Model family; for third-party systems the provider model and version. | AI Development Team |
| Lifecycle stage | Inception, Design, Development, Validation, Pilot, Production, Experimental, Re-evaluation, Retired. | Gate records |
| CBS role | Developer/provider, deployer, integrator (ISO/IEC 22989 and EU AI Act roles). | AI Risk and Ethics Officer |
| Provisional EU AI Act classification | Prohibited / high-risk (Annex I or III) / Art. 6(3) derogation / Art. 50 / minimal; confirmed via AIMS-03-04. | AI Risk and Ethics Officer |
| Data sources, supplier | Main data categories (AIMS-06-01) and suppliers (AIMS-09-01). | AI System Owner |
| Impact assessment status, risk rating | Status of AIMS-03-05 and residual rating from AIMS-03-02. | AI Risk and Ethics Officer |
| Algorithm Register status | Not required / planned / published (with link) / withdrawn. | AI System Owner |
| Last review | Date of last G6 re-evaluation or annual confirmation. | AIMS Manager |
| Link to technical documentation | Location of AIMS-05-02 for the system (A.6.2.7). | AI Development Team |

## Register of AI systems

The register is shown in landscape on the following pages (Table 1: identification and classification; Table 2: governance status).

Table 1 – AI system register: identification and classification

| ID | Name | Purpose | Technique | Stage | CBS role | Provisional EU AI Act classification | Data sources |
|---|---|---|---|---|---|---|---|
| AI-001 | Automated coding of occupation and economic activity | Assign ISCO-08 and NACE (SBI) codes to free-text survey answers; route low-confidence records to coders. | Supervised ML text classification [confirm model family] | Production | Developer/provider and deployer | Not high-risk (statistical use, no decisions on persons); no Art. 50 duty (no interaction with natural persons). To confirm via AIMS-03-04. | Free-text answers from [Labour Force Survey and other surveys]; historical manually coded records |
| AI-002 | ML-based editing and imputation | Detect implausible values and impute missing or erroneous values in survey and register data. | Gradient boosting / ML imputation | Production | Developer/provider and deployer | Not high-risk; no Art. 50 duty. To confirm via AIMS-03-04. | Survey microdata; register data [list registers] |
| AI-003 | Classification of web-scraped products for the CPI | Classify scraped product descriptions into CPI product categories for index compilation. | ML classification | Production | Developer/provider and deployer | Not high-risk; no Art. 50 duty. To confirm via AIMS-03-04. | Web-scraped product data from retailer websites; labelled product samples |
| AI-004 | Internal generative AI assistant | Support staff with drafting text and coding. | Third-party LLM via API | Pilot | Deployer (supplier is provider) | Not high-risk; Art. 50 transparency duties (AI interaction, generated content) – deployer and provider share. To confirm. | Staff prompts; no confidential data allowed (AIMS-08-01) |
| AI-005 | Public AI search/chat assistant | Answer public questions about CBS statistics using StatLine and website content. | LLM with retrieval (RAG) | Planned | Deployer and integrator | Not high-risk; Art. 50 duties apply (interaction with natural persons). To confirm. | Published StatLine tables and website pages; user prompts |
| AI-006 | Land-use classification from imagery | Research into classifying aerial/satellite images for land-use statistics. | Computer vision (deep learning) | Experimental | Developer | Not high-risk; no Art. 50 duty. Experimental route. | Aerial photographs [source, licence]; satellite imagery [e.g. Copernicus Sentinel-2 – confirm]; reference land-use data |

Table 2 – AI system register: governance status

| ID | AI System Owner (role) | Supplier | Impact assessment status | Risk rating (residual) | Algorithm Register | Last review |
|---|---|---|---|---|---|---|
| AI-001 | AI System Owner – [unit responsible for coding of occupation and activity] | None (in-house) [list open-source libraries] | [Not started – planned Q1 2027] (retrospective) | [per AIMS-03-02] | [Check algoritmes.overheid.nl] | [date] |
| AI-002 | AI System Owner – [unit responsible for data editing] | None (in-house) | [Not started – planned Q1 2027] (retrospective) | [per AIMS-03-02] | [Check algoritmes.overheid.nl] | [date] |
| AI-003 | AI System Owner – [CPI unit] | None (in-house); scraping tools [confirm] | [Not started – planned Q1 2027] (retrospective) | [per AIMS-03-02] | [Check algoritmes.overheid.nl] | [date] |
| AI-004 | AI System Owner – [IT / digital workplace unit] | [LLM supplier – confirm] | [In progress for pilot] | [per AIMS-03-02] | [Assess need] | [date] |
| AI-005 | AI System Owner – [Communications / dissemination unit] | [LLM supplier and integrator – confirm] | [To start at G1] | [per AIMS-03-02] | [Publication planned before go-live] | [date] |
| AI-006 | AI System Owner – [research / innovation unit] | None (in-house) [pre-trained models – confirm] | Screening only (experimental route) | [per AIMS-03-02] | Not required while experimental [confirm] | [date] |

Owners are recorded by role and unit only; names are kept in the controlled register. Risk ratings are copied from AIMS-03-02 AI Risk Register and Treatment Plan once approved and are not set in this document.

# Rules for keeping the inventory complete

## Registration rules

- A system is registered at G0 at the latest (AIMS-05-01), and in all cases before any personal or confidential data are used or any output is relied on.

- Each change of stage, role, classification, supplier, owner or risk rating is entered within [10] working days of the gate or decision.

- Every entry is confirmed by its AI System Owner at least annually; entries not confirmed within [one month] of the due date are escalated to the AIGB.

- Retired systems remain in the inventory with status "Retired" for the retention period of their records.

## Is it an AI system? Borderline rules

The test follows the EU AI Act definition and ISO/IEC 22989: a machine-based system that infers from inputs how to generate outputs such as predictions, content, recommendations or decisions, with some degree of autonomy. In case of doubt the system is registered with status "Under assessment" and the AI Risk and Ethics Officer decides within [20] working days. Statistical models such as standard regression used for estimation are not registered unless they are trained and used to make automated outputs in production [confirm boundary with Head of Methodology].

## How new AI is detected

| Channel | Mechanism | Responsible |
|---|---|---|
| Project and work-programme intake | Every new project proposal contains the question "Does this use or develop AI?"; positive answers go to the AIMS Manager. | AIMS Manager |
| Procurement | AIMS-09-02 checklist asks suppliers to declare AI functions, including in updates of existing software (e.g. office suites, survey tools, statistical software, translation and transcription tools). | Procurement |
| IT change management and software asset management | New software, plug-ins and SaaS services are checked for AI features before approval; contract renewals trigger re-check. | CISO / IT |
| Network and cloud-service monitoring | Detection of use of public generative AI services from the CBS network (e.g. via proxy or CASB categories) [confirm tooling]. | CISO |
| Annual attestation | Department heads confirm the list of AI used in their unit, including AI built into tools. | AIMS Manager |
| Concern reporting and audits | Reports under AIMS-02-04 and findings of AIMS-10-02 internal audits are checked against the inventory. | AIMS Manager; Internal Audit function |

## AI inside purchased software

AI embedded in purchased products (for example a generative feature in an office suite or a machine-translation function in a dissemination tool) is registered as a separate entry when it is switched on for CBS use and processes CBS data or produces output used in CBS work. CBS is then usually a deployer. If such a feature is switched off by configuration, this is recorded as evidence rather than as an inventory entry.

# Records, related documents and open items

Records: the register, its change history, annual confirmations and attestations are kept under AIMS-04-04 Control of Documented Information. Related documents: AIMS-05-01; AIMS-05-02; AIMS-03-02; AIMS-03-03 Statement of Applicability; AIMS-03-04; AIMS-07-01 AI Transparency Procedure; AIMS-09-01; AIMS-09-02; AIMS-10-01 AIMS Monitoring and KPI Framework.

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-06-1 | Confirm AI System Owner units, data sources and suppliers for AI-001 to AI-006. | AIMS Manager |
| OI-05-06-2 | Check current Algorithm Register publications of CBS and update status column. | AI System Owners |
| OI-05-06-3 | Copy residual risk ratings from approved AIMS-03-02. | AI Risk and Ethics Officer |
| OI-05-06-4 | Confirm register tool and network detection tooling. | AIMS Manager; CISO |
| OI-05-06-5 | Confirm boundary between registered AI systems and statistical estimation models. | Head of Methodology |
