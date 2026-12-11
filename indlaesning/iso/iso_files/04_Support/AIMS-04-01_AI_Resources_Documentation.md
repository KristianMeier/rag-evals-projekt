Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

AI Resources Documentation

| Document ID | AIMS-04-01 |
|---|---|
| Title | AI Resources Documentation |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clause 7.1; Annex A.4.2–A.4.6 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This document sets out how Statistics Netherlands (CBS) determines, provides and documents the resources needed for its AI Management System (AIMS) and for each AI system in scope. It gives a CBS-level overview of the resources used for AI and a standard Resource Documentation Record (RDR) that every AI System Owner completes and keeps current.

Knowing which data, tools, computing capacity and people an AI system depends on is a precondition for understanding its risks. A model that classifies occupations is only as good as its training labels; a generative assistant is only as safe as the gateway and contract that sit around it. Documented resources therefore feed directly into AIMS-03-01 AI Risk Management Methodology and AIMS-03-04 AI System Impact Assessment Procedure.

# 2  Scope

This document applies to:

- the AIMS as a whole (resources for running, monitoring and improving the management system, clause 7.1);

- every AI system recorded in AIMS-05-06 AI System Inventory, currently AI-001 to AI-006, in every lifecycle stage from experimental to production;

- AI components bought from or hosted by third parties, such as the large language model (LLM) used in AI-004 and AI-005.

It covers all CBS locations (The Hague, Heerlen and Bonaire). Generic IT resources that are not specific to AI (for example the standard workplace) are managed under the CBS information security management system and are referred to rather than repeated.

# 3  References

| Reference | Relevance |
|---|---|
| ISO/IEC 42001:2023 clause 7.1 | Determining and providing resources for the AIMS |
| Annex A.4.2 Resource documentation | Identify and document the resources each AI system needs |
| Annex A.4.3 Data resources | Document data used for AI (detailed in AIMS-06-01) |
| Annex A.4.4 Tooling resources | Document tools used to develop, deploy and operate AI |
| Annex A.4.5 System and computing resources | Document hosting, compute and infrastructure |
| Annex A.4.6 Human resources | Document roles and competences needed (linked to AIMS-04-02) |
| ISO/IEC 22989; ISO/IEC 23894 | Terminology; resource-related risk sources |
| BIO2 v1.3 (Government Gazette 2026, 7416) | Asset management and hosting controls for government information systems |
| CBS Act; Regulation (EC) No 223/2009 | Statistical confidentiality constraints on where microdata may be processed |
| Central government cloud policy [verify current version] | Conditions for using public cloud services |

# 4  Terms

Terms and abbreviations are defined in AIMS-00-02 Terms, Definitions and Abbreviations. Specific to this document:

- Resource Documentation Record (RDR) – the completed template in section 6.8 for one AI system, stored in the AI system file.

- LLM gateway – the central CBS service through which all calls to external LLM APIs are routed, providing authentication, logging, content filtering and usage limits.

- Secure processing environment – the CBS-controlled environment in which confidential microdata may be processed [confirm internal name].

# 5  Roles and responsibilities

| Role | Responsibilities in this document |
|---|---|
| AI System Owner | Completes and maintains the RDR for their AI system; requests resources through the planning cycle; escalates shortfalls that affect risk. |
| AI Development Team | Supplies technical content for the RDR (data, tools, compute, dependencies) and updates it on every significant change. |
| AIMS Manager | Maintains the CBS-level resource overview (section 6.1); checks RDR completeness at lifecycle gates; reports resource adequacy to management review. |
| CBS Management Board / DG | Provides the resources needed for the AIMS through the annual planning and budget cycle. |
| AIGB | Approves this document; decides on resource-related risks rated High; prioritises competing resource requests. |
| CISO | Advises on hosting, security and sovereignty of computing resources; confirms BIO2 alignment. |
| DPO | Advises on personal data in data resources and on processor agreements with suppliers. |
| Head of Methodology | Confirms that methodological capacity (validation, manual coding, quality checks) is sufficient. |
| Procurement | Ensures that supplier contracts provide the resource information needed (via AIMS-09-02). |

# 6  Content

## 6.1  Resources for the AIMS (clause 7.1)

The Management Board provides the resources needed to establish, run and improve the AIMS. The AIMS Manager prepares an annual resource statement as part of the CBS planning and control cycle and presents it to management review (AIMS-10-03 Management Review Procedure). The baseline below is an initial estimate to be confirmed.

| Resource | Estimate | Notes |
|---|---|---|
| AIMS Manager | [1.0 FTE] | Day-to-day running of the AIMS, document control, KPI reporting. |
| AI Risk and Ethics Officer | [1.0 FTE] | Second-line risk and impact assessment methodology and review. |
| Methodological validation (Head of Methodology) | [0.5 FTE] | Independent validation of AI-001 to AI-003 and AI-006; see AIMS-05-03. |
| Internal Audit function | [0.2 FTE] | Annual AIMS audit programme (AIMS-10-02). |
| DPO, CISO, Communications, Procurement | [0.1–0.2 FTE each] | Advice, reviews, transparency and supplier work. |
| Competence and literacy programme | [EUR – confirm] | E-learning, role-based training, external courses (AIMS-04-02). |
| AIMS tooling | [EUR – confirm] | Register and workflow tooling for risks, incidents and nonconformities; document management system. |
| External support | [EUR – confirm] | Certification readiness review, specialist assessments (e.g. IAMA facilitation). |

## 6.2  Documentation principles

Each AI system has one RDR. The RDR is:

- created at the design gate of AIMS-05-01 AI System Lifecycle Procedure and completed before deployment approval in AIMS-05-04 AI Deployment and Release Procedure;

- updated whenever a resource changes significantly (new data source, new model supplier, move to different hosting, loss of key staff) and at least once a year;

- referenced from the AI system entry in AIMS-05-06 AI System Inventory and used as input to the risk and impact assessments;

- proportionate – an experimental system such as AI-006 may record planned resources and mark items as “to be determined”, but must be complete before production.

## 6.3  Data resources (A.4.3)

Data is the most sensitive resource CBS uses for AI. Detailed requirements for acquisition, quality, provenance and preparation are set in AIMS-06-01 Data Management for AI Procedure and AIMS-06-02 Data Quality and Provenance Standard. The RDR records, for each data resource, at least: name and description; source and provenance (survey, administrative register, web source, imagery supplier); legal basis for use (CBS Act, Regulation (EC) No 223/2009, GDPR); confidentiality class; whether it contains personal data; where it is stored; how labels were created; known quality limitations; and retention.

| Data category at CBS | Examples by use case | Key resource considerations |
|---|---|---|
| Survey responses (microdata) | Free-text occupation and activity answers (AI-001); survey records for editing and imputation (AI-002) | Confidential microdata; may only be processed in the secure processing environment; never sent to external AI services. |
| Administrative register data | Register variables used as predictors for imputation (AI-002) [confirm registers] | Supplied under the CBS Act; use limited to statistical purposes; linkage keys are pseudonymised. |
| Manually coded training labels | Historical answers coded by expert coders to ISCO and NACE (AI-001) | Label quality determines model quality; coder agreement must be measured and recorded. |
| Web-scraped and retailer data | Product names, descriptions and prices (AI-003) | Terms of use and scraping policy of sources; drift when retailers change websites. |
| Aerial and satellite imagery | Imagery and reference land-use labels (AI-006) | Licence terms; large volumes; may show identifiable property but not normally persons. |
| Published statistics and metadata | StatLine tables, methodological descriptions, cbs.nl pages (AI-005 retrieval corpus) | Public, but must be current and authoritative; versioning of the index. |
| Prompts and outputs | Staff prompts to AI-004; public questions to AI-005 | May contain personal or confidential data by mistake; logging and retention per AIMS-04-04. |

## 6.4  Tooling resources (A.4.4)

Tooling covers the software used to develop, test, deploy, monitor and govern AI systems. CBS aims for a small set of approved, centrally supported tools so that controls (access, logging, versioning) are applied once and reused. The list below is the target landscape; product names are placeholders.

| Tool category | Purpose | Used by | Status |
|---|---|---|---|
| Analysis and ML development environment | Python/R environment inside the secure processing environment for model development [confirm platform] | AI-001, 002, 003, 006 | [In use] |
| Code repository and version control | Versioning of code, configuration and model cards; peer review | All | [In use] |
| Experiment tracking and model registry | Record training runs, data versions, metrics; register approved model versions | AI-001, 002, 003, 006 | [To be implemented] |
| MLOps / deployment pipeline | Automated testing and controlled release to production (AIMS-05-04) | AI-001, 002, 003 | [Partly in place] |
| Monitoring and dashboards | Accuracy, drift, confidence distribution, override rates (AIMS-05-05, AIMS-08-02) | All production systems | [Partly in place] |
| LLM gateway | Single access point to external LLM APIs; authentication, logging, content and personal-data filters, quotas | AI-004, AI-005 | [Pilot] |
| Retrieval index and orchestration | Indexing of published content; retrieval and prompt templates | AI-005 | [Planned] |
| Annotation tool | Manual coding and labelling, double coding for quality measurement | AI-001, AI-006 | [In use / planned] |
| GPU workload tooling | Training and inference of deep learning models | AI-006 | [Experimental] |

New tools are requested through the procedure in AIMS-08-01 AI Acceptable Use Policy (section on requesting a new AI tool) and, where purchased, assessed using AIMS-09-02 AI Procurement Requirements Checklist. Open-source libraries are recorded with version numbers in the RDR and in the software bill of materials kept in the code repository.

## 6.5  System and computing resources (A.4.5)

The choice of where an AI system runs is driven by three CBS-specific considerations:

- Statistical confidentiality and sovereignty. Confidential microdata stays in CBS-controlled infrastructure. Any external hosting must keep data in the EU/EEA, be covered by a processing agreement and comply with BIO2 and the central government cloud policy [verify]. Systems that only process public data (for example the retrieval corpus of AI-005) may use approved cloud services after a CISO and DPO review.

- Continuity of statistical production. AI-001 to AI-003 feed official statistics with fixed release calendars. Their hosting must support recovery within the time the release calendar allows and a fallback to the non-AI process (manual coding, rule-based editing, manual classification).

- Energy and environmental impact. CBS records an estimate of energy use for training and inference of each system, prefers smaller and more efficient models where accuracy allows, and asks suppliers of LLM services for energy and location information (via AIMS-09-02). Energy estimates are reported annually to management review.

| System | Hosting | Compute | Data location | Energy note |
|---|---|---|---|---|
| AI-001 | On-premises, secure environment | CPU; periodic retraining | CBS data centre [confirm] | Low; retraining [quarterly] |
| AI-002 | On-premises, secure environment | CPU; batch runs per statistic | CBS data centre | Low to moderate |
| AI-003 | On-premises [confirm] | CPU; frequent batch classification | CBS data centre | Low |
| AI-004 | Supplier cloud via LLM gateway | Supplier GPU | EU region [confirm contract] | Supplier figure requested |
| AI-005 | Hybrid: CBS-hosted retrieval; LLM via gateway | Supplier GPU + CBS CPU | EU [to be decided] | To be estimated before go-live |
| AI-006 | On-premises GPU or approved research cloud [to be decided] | GPU for training | EU | Highest per run; log GPU hours |

## 6.6  Human resources (A.4.6)

Each AI system depends on people with specific competences. The RDR records the roles involved, estimated FTE and any single points of dependency. Competence requirements and training per role are set in AIMS-04-02 AI Competence and Literacy Programme. Where a key competence rests with one person, the AI System Owner records this as a risk in AIMS-03-02 AI Risk Register and Treatment Plan and agrees a mitigation (documentation, second person trained, supplier support).

| System | AI System Owner | Development and operation | Oversight and quality | Indicative FTE |
|---|---|---|---|---|
| AI-001 | [Head of division producing labour and business statistics] | Data scientists, ML engineer | Expert coders for low-confidence cases; methodologist | [3–5 incl. coders] |
| AI-002 | [Head of data processing division] | Data scientists | Statistical analysts; methodologist | [2–3] |
| AI-003 | [Head of price statistics] | Data scientists; web-scraping engineer | Price analysts | [2] |
| AI-004 | [Chief Information Officer office] | Gateway engineers; supplier | Pilot users; acceptable use coordinators | [1–2] |
| AI-005 | [Head of Communications / Dissemination] | Developers; content editors | Answer reviewers; Communications | [3 during build] |
| AI-006 | [Head of research/innovation unit] | Researchers in computer vision | Geo-statisticians; methodologist | [1–2] |

## 6.7  Resource gaps and escalation

Where an AI System Owner cannot obtain a resource needed to operate a system within accepted risk levels (for example insufficient manual coders to handle low-confidence cases in AI-001), they record the gap in the RDR, assess it with AIMS-03-01 AI Risk Management Methodology, and escalate according to the risk acceptance levels: Low and Medium within the business line, High to the AIGB. A Critical resource gap means the system must not be deployed or must fall back to its non-AI process.

## 6.8  Template – Resource Documentation Record (RDR)

| Part | Field | Guidance |
|---|---|---|
| A | System identification | AI system ID and name (from AIMS-05-06); lifecycle stage; AI System Owner (role); CBS role under the EU AI Act; RDR version and date. |
| B | Data resources | Per data resource: description, source and provenance, legal basis, confidentiality class, personal data (yes/no), storage location, labelling method, known limitations, retention. Refer to AIMS-06-01 records. |
| C | Tooling resources | Development tools, libraries and versions, model registry entry, deployment pipeline, monitoring tools, gateway, supplier APIs. |
| D | System and computing resources | Hosting model, data location, compute type and capacity, availability requirement, fallback process, energy estimate (training and inference), dependencies on other systems. |
| E | Human resources | Roles, FTE, required competences (link to AIMS-04-02), single points of dependency, external contractors. |
| F | Third-party resources | Suppliers, contracts and processing agreements, information supplied by the provider (model documentation, usage policies), exit arrangements (AIMS-09-01). |
| G | Gaps and risks | Resource gaps, linked risk IDs in AIMS-03-02, actions and owners. |
| H | Review | Reviewed by AIMS Manager (date); next review date. |

## 6.9  Filled example – AI-001 Automated coding of ISCO and NACE

| A Identification | AI-001; Production; AI System Owner: [Head of division – confirm]; CBS role: developer/provider and deployer; not assumed high-risk (to be confirmed in impact assessment). |
|---|---|
| B Data | Training data: [n] free-text answers on occupation and economic activity from [Labour Force Survey and business surveys – confirm], manually coded by expert coders; confidential microdata, may contain incidental personal data. Labels: ISCO-08 and NACE Rev. 2 [verify current versions] codes; inter-coder agreement measured on a double-coded sample of [x %]. Production input: new survey answers per survey wave; stored in the secure processing environment; retention per CBS selection list [confirm]. Known limitations: rare occupations under-represented; spelling and dialect variation; drift when new occupations emerge. |
| C Tooling | Python ML environment [confirm libraries and versions]; code in CBS repository; model registered with version, training data snapshot and metrics; monitoring dashboard for confidence distribution and agreement with manual coding sample. |
| D Computing | On-premises CPU servers in CBS data centre; retraining [quarterly]; availability aligned to survey processing calendar; fallback: full manual coding by coding team; energy: low (estimate [x] kWh per retraining). |
| E Human | Data scientists [2 FTE]; expert coders handling cases below the confidence threshold [x FTE]; methodologist for validation [0.2 FTE]. Single point of dependency: model maintenance knowledge – mitigated by documentation and second developer. |
| F Third parties | None for core model; open-source libraries only. |
| G Gaps and risks | Coder capacity during peak waves [risk ID – link to AIMS-03-02]; model registry not yet implemented (improvement CI-03 in AIMS-11-02). |
| H Review | Reviewed [date]; next review [date + 12 months]. |

## 6.10  Filled example – AI-004 Internal generative AI assistant

| A Identification | AI-004; Pilot; AI System Owner: [CIO office – confirm]; CBS role: deployer (supplier is provider of the general-purpose AI model and system); Art. 50 transparency applies. |
|---|---|
| B Data | No training by CBS. Input: staff prompts and uploaded documents of classification up to [CBS Internal – confirm]; confidential microdata and special-category personal data are prohibited (AIMS-08-01). Prompts and outputs logged in the LLM gateway for [30 days – confirm] for security and abuse monitoring; access restricted to gateway administrators and CISO. |
| C Tooling | LLM gateway with single sign-on, personal-data and classification filters, usage quotas and logging; supplier API [model and version – confirm]; user interface [confirm]. |
| D Computing | Supplier-hosted inference in EU region [confirm in contract]; no CBS GPU capacity; availability best-effort (not used for statistical production); fallback: work without the assistant; energy: supplier asked to provide estimates per 1,000 requests [open]. |
| E Human | Gateway engineers [1 FTE]; pilot coordinator; [n] pilot users who completed Tier 1 training (AIMS-04-02). |
| F Third parties | Supplier contract with processing agreement, no-training-on-customer-data clause, EU data location, incident notification duty, exit and deletion terms (AIMS-09-01, AIMS-09-02). |
| G Gaps and risks | Dependency on a single supplier; changing model versions without notice; staff entering confidential data – controls in AIMS-08-01 and gateway filters. |
| H Review | Reviewed [date]; next review at end of pilot or [date + 6 months]. |

# 7  Records

| Record | Owner | Retention |
|---|---|---|
| Resource Documentation Record per AI system (all versions) | AI System Owner | Life of the system + [7 years] (see AIMS-04-04) |
| Annual AIMS resource statement | AIMS Manager | [7 years] |
| Energy use estimates | AI System Owner | [7 years] |

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-05-06 | AI System Inventory | Inventory references each RDR |
| AIMS-06-01 | Data Management for AI Procedure | Detailed data management |
| AIMS-06-02 | Data Quality and Provenance Standard | Data quality and provenance |
| AIMS-04-02 | AI Competence and Literacy Programme | Competence requirements for human resources |
| AIMS-03-02 | AI Risk Register and Treatment Plan | Risks arising from resource gaps |
| AIMS-09-02 | AI Procurement Requirements Checklist | Supplier information on resources |
| AIMS-10-03 | Management Review Procedure | Resource adequacy as review input |
