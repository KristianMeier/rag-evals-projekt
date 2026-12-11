Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-01-03 AIMS Scope Statement

| Document ID | AIMS-01-03 |
|---|---|
| Title | AIMS Scope Statement |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | CBS Management Board |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 4.3 (determining the scope of the AIMS); related to 4.4 and 6.1.3 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This document defines the boundaries and applicability of the CBS AI management system (AIMS). It states what is in and out of scope, with justification, and the interfaces with other management systems and parties. It implements clause 4.3 of ISO/IEC 42001:2023 and provides the scope text for any certificate.

# 2 Scope

This statement applies to the whole AIMS. It is based on the issues in AIMS-01-01 Context Analysis and the requirements in AIMS-01-02 Interested Parties Register.

# 3 References

- ISO/IEC 42001:2023 clauses 4.3 and 4.4; clause 6.1.3 (Statement of Applicability).

- ISO/IEC 42006 (requirements for bodies certifying AI management systems) – for the wording of the certificate scope.

# 4 Terms

Terms and abbreviations are defined in AIMS-00-02 Terms, Definitions and Abbreviations.

# 5 Roles and responsibilities

- AIMS Manager: maintains the scope statement and proposes changes.

- AI Governance Board (AIGB): reviews scope changes and decides on boundary cases (whether a system is an AI system in scope).

- CBS Management Board: approves the scope statement and any change to it.

- AI System Owners: report new or changed systems so that the inventory and scope stay correct.

# 6 Scope of the AIMS

## 6.1 Scope statement for certification

The following text is the CBS AIMS scope. It is suitable for use on a certificate:

| Scope statement |
|---|
| The AI management system of Statistics Netherlands (CBS) governing the development, provision and use of AI systems for the production and dissemination of official statistics and for internal support of CBS staff, including systems developed in-house and systems supplied by third parties, across their life cycle from inception to retirement, as recorded in the AI System Inventory (AIMS-05-06), carried out at CBS locations in The Hague, Heerlen and Bonaire, in accordance with the Statement of Applicability (AIMS-03-03), version [x]. |

## 6.2 In scope

### 6.2.1 AI systems

All AI systems recorded in AIMS-05-06 AI System Inventory are in scope. On the date of this document these are:

| ID | AI system | Stage | Lifecycle stages in scope | CBS role (provisional) |
|---|---|---|---|---|
| AI-001 | Automated coding of free-text survey answers to ISCO and NACE | Production | Operation, monitoring, change, retirement; retrospective documentation of design and validation | Developer/provider and deployer |
| AI-002 | ML-based editing and imputation of survey and register data | Production | As AI-001 | Developer/provider and deployer |
| AI-003 | Classification of web-scraped product data for the CPI | Production | As AI-001, plus data acquisition | Developer/provider and deployer |
| AI-004 | Internal generative AI assistant for staff | Pilot | Procurement, configuration, deployment, use, monitoring, supplier management | Deployer (supplier is provider) |
| AI-005 | Public-facing AI search/chat assistant for CBS website and StatLine | Planned | All stages from inception; supplier management | Deployer and integrator (provider role to be confirmed – see AIMS-01-01) |
| AI-006 | Classification of aerial/satellite images for land-use statistics | Experimental | Inception, design, development and validation; controls applied proportionately until a decision to move to production | Developer |

Any new AI system becomes in scope when it is registered in AIMS-05-06 AI System Inventory, which must happen at the inception stage defined in AIMS-05-01 AI System Lifecycle Procedure.

### 6.2.2 Organisational units

All CBS units that own, develop, operate, procure or use AI systems, or perform an AIMS role, are in scope. These include: the CBS Management Board and Director-General; the statistical divisions owning AI-001 to AI-003 and AI-006 [names to be confirmed]; the IT division and the AI Development Team [name to be confirmed]; the methodology function; Communications and the web/StatLine team (AI-005); Procurement; HR (competence); the DPO, CISO, AI Risk and Ethics Officer and AIMS Manager; and the Internal Audit function.

### 6.2.3 Locations

| Location | AI-related activities in scope |
|---|---|
| The Hague | Governance (Management Board, AIGB), development and operation of AI systems, communications and web (AI-005), use of AI-004. |
| Heerlen | Development and operation of AI systems, data collection and processing, IT operations, use of AI-004 [confirm distribution of teams]. |
| Bonaire (Caribbean Netherlands) | Use of AI-004 and of statistics produced with AI-001/AI-002 outputs; no AI development. Applicable privacy law to be confirmed [verify]. |
| Supplier and cloud locations | Not CBS locations, but services used by in-scope AI systems are controlled through AIMS-09-01 AI Supplier and Customer Management Procedure. |

## 6.3 Out of scope and justification

| Exclusion | Justification and how it is controlled |
|---|---|
| Rule-based algorithms and classical statistical methods that are not AI systems (for example fixed edit rules, regression estimators, seasonal adjustment) | They do not meet the AI system definition in AIMS-00-02 Terms, Definitions and Abbreviations. They remain governed by the statistical quality framework and, where relevant, the Algorithm Register. Boundary cases are decided by the AIGB, using the Commission guidelines on the AI system definition. |
| AI features embedded in standard commercial software that CBS does not design or configure (for example spam filtering, endpoint security, spell checking) | CBS cannot influence their design; they are managed as supplier products under the ISMS and procurement. Generative AI features in office software are not excluded: their use falls under AIMS-08-01 AI Acceptable Use Policy and the AIMS. |
| AI models built by external researchers in the remote access environment on their own responsibility | CBS is not provider or deployer of these models. CBS's role as data provider, the rules for AI use in remote access and output checks on confidentiality remain in scope (AIMS-06-01). |
| AI systems operated by Eurostat, other ESS members or other government bodies that CBS does not use | Not under CBS control. If CBS uses such a system, it becomes in scope as deployer. |
| Private use of public AI tools by staff outside CBS systems for non-work purposes | Not a CBS activity. Use of such tools for CBS work is regulated by AIMS-08-01 AI Acceptable Use Policy. |

No Annex A control is excluded on the basis of these scope boundaries. Control applicability is justified in AIMS-03-03 Statement of Applicability.

## 6.4 Interfaces and dependencies

The AIMS is integrated with existing CBS management systems. The table shows what the AIMS uses from each, and what it provides.

| Interface | Owner (role) | AIMS uses | AIMS provides |
|---|---|---|---|
| Information security management system (ISO/IEC 27001-based, BIO2) | CISO | Security risk assessment, access control, logging, security incident handling, supplier security requirements | AI-specific threats (prompt injection, data poisoning, model theft); AI system inventory |
| Privacy management (GDPR/UAVG) | DPO | DPIA method, register of processing activities, data breach procedure | AI impact assessment that embeds the DPIA; AI-specific privacy risks |
| Statistical quality management | Head of Methodology | Quality framework, method change procedure, quality reporting, ESS peer review | Validation evidence for AI-derived statistics |
| Records management and archiving (Public Records Act) | [Records manager – confirm role] | Retention schedules, archive systems | Classification of AIMS records and AI artefacts (models, logs) |
| Enterprise risk management | [Risk manager – confirm role] | Risk appetite and reporting cycle | AI risk profile for the corporate risk report |
| Integrity and whistleblowing | [Integrity coordinator – confirm role] | Confidential integrity counsellors, statutory reporting procedure | AI concern channel (AIMS-02-04) |
| IT operations and IT suppliers | [Head of IT – confirm role] | Hosting, platforms, change management, service management | AI deployment and monitoring requirements |
| Procurement | Procurement | Tendering and contract management | AI procurement requirements (AIMS-09-02) |
| HR | [HR director – confirm] | Job profiles, learning and development | AI competence requirements (AIMS-04-02) |

Main external dependencies: suppliers of the LLM services used by AI-004 and AI-005 [supplier names to be confirmed]; cloud and hosting providers [confirm]; providers of satellite and aerial imagery for AI-006 [confirm]; Eurostat and international bodies for classifications (ISCO, NACE, COICOP) used by AI-001 and AI-003.

## 6.5 Review of the scope

The scope is reviewed at each management review (AIMS-10-03) and when an AI system is added, retired or changes stage, when CBS takes a new role (for example offering an AI service to other organisations), or when the organisation or locations change. A change to the certificate scope text requires approval by the CBS Management Board and must be notified to the certification body.

# 7 Records

- Approved scope statement and change history.

- AIGB decisions on boundary cases (with justification).

- AI System Inventory AIMS-05-06 snapshot at each scope review.

# 8 Related documents

AIMS-00-01 AIMS Manual; AIMS-01-01 Context Analysis; AIMS-01-02 Interested Parties Register; AIMS-03-03 Statement of Applicability; AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-06 AI System Inventory; AIMS-08-01 AI Acceptable Use Policy; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-10-03 Management Review Procedure.
