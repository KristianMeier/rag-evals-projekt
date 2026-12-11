Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI System Impact Assessment Procedure

AIMS-03-04

| Field | Value |
|---|---|
| Document ID | AIMS-03-04 |
| Title | AI System Impact Assessment Procedure |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AI Risk and Ethics Officer |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clauses 6.1.4, 8.4; Annex A.5.2, A.5.3, A.5.4, A.5.5 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AI Risk and Ethics Officer | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose

This procedure describes how Statistics Netherlands (CBS) assesses the potential consequences of its AI systems for individuals, groups of individuals and society, and how the results are used in AI risk management. It implements the ISO/IEC 42001 requirements on AI system impact assessment (clause 6.1.4 and its operation under clause 8.4) and Annex A controls A.5.2 to A.5.5, following the guidance of ISO/IEC 42005.

A central aim is one integrated assessment instead of four. Dutch public bodies may need a GDPR data protection impact assessment (DPIA), the Impact Assessment for Human Rights and Algorithms (IAMA, in Dutch Impact Assessment Mensenrechten en Algoritmes), an AI Act risk classification and, for high-risk systems used by public bodies, a fundamental rights impact assessment (FRIA, AI Act Art. 27). CBS performs these as modules of a single assessment, recorded in AIMS-03-05 AI System Impact Assessment Template, so that the same facts are collected once and the conclusions are consistent.

# 2  Scope

The procedure applies to every AI system in the AIMS scope (AIMS-01-03 AIMS Scope Statement) and registered in AIMS-05-06 AI System Inventory, whether developed internally (AI-001, AI-002, AI-003, AI-006), procured as a service (AI-004) or integrated from third-party components (AI-005). It applies at every lifecycle stage defined in AIMS-05-01 AI System Lifecycle Procedure, from idea to retirement. It also applies to procurement of AI services and to pilots, experiments and proofs of concept that use real CBS data.

Out of scope: conventional statistical methods and deterministic rule-based software that do not meet the AI system definition in AIMS-00-02 Terms, Definitions and Abbreviations. In case of doubt the AI Risk and Ethics Officer decides; algorithms outside the AI definition may still require a DPIA or an Algorithm Register entry under other CBS procedures.

# 3  References

| Reference | Use in this procedure |
|---|---|
| ISO/IEC 42001:2023 clause 6.1.4, 8.4; Annex A.5.2–A.5.5 | Requirements and controls for impact assessment |
| ISO/IEC 42005:2025 | Guidance on process, timing, content and documentation of AI system impact assessments |
| ISO/IEC 23894:2023 | Link between impact and risk assessment |
| Regulation (EU) 2024/1689 (AI Act), amended by Regulation (EU) 2026/1744 | Art. 5 (prohibited practices), Art. 6 and Annex III (high-risk classification), Art. 25 (value chain), Art. 26–27 (deployer obligations and FRIA), Art. 50 (transparency) |
| GDPR Art. 35 and UAVG; AP list of processing requiring a DPIA | DPIA requirement and content |
| IAMA (Ministry of the Interior and Kingdom Relations, 2021) and Algoritmekader | Dutch human rights and algorithms assessment; government algorithm framework |
| CBS Act; Regulation (EC) No 223/2009; European Statistics Code of Practice | Confidentiality, independence and quality principles assessed under societal impact |
| Public Records Act (Archiefwet) and CBS selection list | Retention of assessments |

# 4  Terms

Definitions are in AIMS-00-02 Terms, Definitions and Abbreviations. Specific terms used here:

- Integrated AI impact assessment (IAIA) – the single CBS assessment that combines the ISO/IEC 42001 impact assessment with the DPIA, IAMA, FRIA and AI Act classification modules that apply.

- Screening – a short questionnaire that decides whether a full IAIA is needed and which modules apply.

- Affected parties – individuals, groups and organisations whose interests may be affected by the AI system or its outputs, including respondents, data subjects in registers, users of statistics, staff and society at large.

# 5  Roles and responsibilities

| Role | Responsibility |
|---|---|
| AI System Owner | Accountable for the assessment of his or her system; initiates screening; ensures the assessment is complete, mitigations are implemented and the assessment is kept up to date. |
| AI Development Team | Prepares the system description, data description, test results and technical mitigation proposals. |
| AI Risk and Ethics Officer | Owns this procedure; performs the screening review; facilitates the assessment workshop; quality-reviews the IAIA; ensures consistency with AIMS-03-01 AI Risk Management Methodology and transfers impacts to AIMS-03-02 AI Risk Register and Treatment Plan. |
| Data Protection Officer (DPO) | Advises on the DPIA module as required by GDPR Art. 35(2); reviews privacy conclusions. The DPO advises but does not approve. |
| CISO | Reviews confidentiality and security impacts and mitigations; links to the BIO2 risk analysis. |
| Head of Methodology | Assesses impacts on statistical quality, comparability and trust; confirms validation evidence. |
| Communications | Advises on transparency measures and public communication (AI-005, Algorithm Register). |
| AI Governance Board (AIGB) | Approves full IAIAs and their conclusions (including AI Act classification); decides on escalated impacts; approves screenings concluding that no full IAIA is needed via the quarterly consolidated list. |
| Internal Audit function | Audits compliance with this procedure as part of AIMS-10-02 Internal Audit Procedure and Programme. |

# 6  Procedure

## 6.1  When an assessment is required

A screening is mandatory in each of the following cases. Where the screening indicates that a full IAIA is needed, it must be approved before the relevant stage gate is passed.

Table 6-1  Triggers

| Trigger | Timing | Type |
|---|---|---|
| New AI system, pilot or experiment using real data, or procurement of an AI service | At the idea/initiation gate; full IAIA before design approval, updated before deployment | Screening + full IAIA where indicated |
| Significant change: new intended purpose or user group, new data source or category of personal data, new model type or supplier model version, change of autonomy level (e.g. lower confidence threshold for automatic coding), change of CBS AI Act role | Before release of the change (AIMS-05-04 AI Deployment and Release Procedure) | Update of affected sections |
| Move from experimental or pilot stage to production (e.g. AI-006, AI-004) | Before production stage gate | Full IAIA review |
| Incident of severity S1 or S2, or concern report under AIMS-02-04 AI Concern Reporting Procedure indicating harm | Within 20 working days after containment | Targeted review |
| New or amended legislation or guidance that may change classification (e.g. Commission guidelines on high-risk classification) | Within 3 months | Classification review |
| Periodic review | Annually for production and public-facing systems; every two years for internal low-impact systems | Review and re-approval |
| Retirement of an AI system | Before decommissioning | Short assessment of retirement impacts (data, continuity of series) |

## 6.2  Screening

The AI System Owner completes the screening questions in part A of AIMS-03-05, with support from the AI Development Team. The AI Risk and Ethics Officer reviews the answers within 10 working days. A yes to any question in group 1 or 2 requires a full IAIA; the answers in group 3 determine which modules are included.

Table 6-2  Screening questions

| # | Screening question | If yes |
|---|---|---|
| Group 1 – Prohibited or high-risk indicators |  |  |
| 1.1 | Could the system fall under any prohibited practice of AI Act Art. 5 (e.g. social scoring, emotion recognition in the workplace, untargeted scraping of facial images)? | Stop; escalate to AIGB immediately |
| 1.2 | Is the system, or could its outputs be, used in an area listed in AI Act Annex III (e.g. access to public services or benefits, employment, law enforcement, migration) or as a safety component? | Full IAIA with AI Act classification and FRIA modules |
| 1.3 | Are outputs used to take or prepare decisions about identifiable persons or businesses (by CBS or others)? | Full IAIA; note: this would conflict with the statistical-purpose principle |
| Group 2 – Significant impact indicators |  |  |
| 2.1 | Are outputs used directly in published official statistics or public information? | Full IAIA |
| 2.2 | Does the system interact directly with members of the public or generate content they see? | Full IAIA with Art. 50 transparency module |
| 2.3 | Could errors or bias affect particular groups (by region, gender, age, origin, sector, firm size) differently? | Full IAIA with IAMA/fundamental rights module |
| 2.4 | Is confidential microdata processed by or shared with a third party (supplier, cloud, external model)? | Full IAIA with confidentiality module |
| 2.5 | Does the system replace or substantially change an existing statistical method or human task? | Full IAIA including trend-break and workforce assessment |
| Group 3 – Module selection |  |  |
| 3.1 | Are personal data processed (including pseudonymised data and free-text answers)? Does the processing match an item on the AP DPIA list or two or more EDPB criteria? | DPIA module |
| 3.2 | Is this a new algorithm with potential effect on citizens, or does it require an Algorithm Register entry? | IAMA module |
| 3.3 | Does CBS develop, substantially modify or put its name on the system (possible provider role)? | AI Act role and value-chain module |
| 3.4 | Does training or operation require significant computing resources (e.g. GPU training, heavy LLM use)? | Environmental module |

If all answers are no, the screening itself is the record. It is added to the quarterly list submitted to the AIGB, and the system is screened again at the next trigger.

## 6.3  Performing the integrated assessment

The full IAIA follows the structure of AIMS-03-05 AI System Impact Assessment Template and is performed in five steps.

- Prepare – the AI System Owner assembles the assessment team (at least AI Development Team, AI Risk and Ethics Officer, Head of Methodology or delegate, and the DPO and CISO where their modules apply). The team collects the system description, data documentation (AIMS-06-01 Data Management for AI Procedure, AIMS-06-02 Data Quality and Provenance Standard), design documentation (AIMS-05-02 AI Requirements and Design Template) and available V&V results (AIMS-05-03 AI Verification and Validation Procedure).

- Describe – the team describes the system, intended purpose, reasonably foreseeable misuse, deployment context, affected parties and data. For third-party systems, supplier documentation obtained under AIMS-09-01 AI Supplier and Customer Management Procedure is used.

- Classify – the team determines the AI Act classification and CBS role (section 6.5).

- Assess – in a workshop, the team identifies potential impacts per category (section 6.4), including benefits, and rates their severity and likelihood using the scales of AIMS-03-01 AI Risk Management Methodology. Where possible, affected parties or their representatives are consulted (e.g. user panels for AI-005, coding staff for AI-001, the Works Council for AI-004).

- Conclude – the team proposes mitigations, rates the residual impact, defines human oversight and transparency measures and formulates the conclusion: proceed, proceed with conditions, or do not proceed.

An IAIA for a new system normally takes 3 to 6 weeks. The AI Risk and Ethics Officer may allow a shortened assessment for minor changes, covering only the affected sections.

## 6.4  Impacts to assess

### 6.4.1  Impacts on individuals and groups (A.5.4)

CBS AI systems produce statistics, not decisions about persons. The assessment therefore looks at indirect and aggregate effects as well as direct ones:

- Non-discrimination and equal treatment – whether performance differs between groups and whether this leads to under- or over-estimation for those groups in published statistics (e.g. occupations of migrants in AI-001, small businesses in AI-002, regions in AI-006).

- Privacy and data protection – processing of personal data in training and operation, data minimisation, risk of re-identification, chat logs (AI-005), prompts (AI-004).

- Statistical confidentiality – whether persons or businesses can be identified from outputs, models or logs (CBS Act).

- Autonomy and human dignity of staff – effects on coders and analysts whose tasks change (AI-001, AI-002), surveillance concerns, de-skilling.

- Access to information – whether members of the public get correct, understandable and accessible information (AI-005), including people with disabilities or low literacy.

- Freedom of expression and information – whether public-facing systems restrict or distort information.

### 6.4.2  Societal impacts (A.5.5)

- Trust in official statistics – effect on the perceived independence, impartiality and reliability of CBS; risk of misinformation attributed to CBS.

- Quality of public decision-making – use of AI-produced statistics in policy, wage and contract indexation, financial markets and research; trend breaks.

- Democratic processes – especially for public-facing assistants during election periods.

- Environmental impact – energy and resource use of training and inference.

- Labour market and economic effects – changes in work at CBS and among suppliers.

- European statistical system – comparability with other NSIs and Eurostat requirements.

### 6.4.3  Rating

Each impact is rated for severity (impact scale 1–5) and likelihood (1–5) as defined in AIMS-03-01 AI Risk Management Methodology, using the descriptors for dimension (1) individuals and fundamental rights and dimension (2) statistical quality and public trust in particular. Positive impacts (benefits) are described qualitatively. Any impact with a residual score of 10 or higher is escalated to the AIGB and recorded as a risk in AIMS-03-02 AI Risk Register and Treatment Plan.

## 6.5  AI Act classification and role

Each full IAIA documents the AI Act position in a structured way:

- Is the system an AI system under Art. 3(1)? (If not, record the reason and stop this module.)

- Does any prohibited practice apply (Art. 5)?

- Is it high-risk under Art. 6(1) (Annex I products) or Art. 6(2) and Annex III, taking into account the Art. 6(3) exceptions and Commission guidelines?

- Do transparency obligations under Art. 50 apply (interaction with natural persons, generated content, deep fakes)?

- Which role does CBS have (provider, deployer, importer, distributor) and could a change under Art. 25 make CBS a provider?

- Are general-purpose AI models used, and what information does CBS need from the model provider?

The provisional classification in the AIMS (none of AI-001 to AI-006 high-risk; transparency obligations for AI-004 and AI-005) is confirmed or corrected by the IAIA and approved by the AIGB. The result is recorded in AIMS-05-06 AI System Inventory and AIMS-12-01 Regulatory Crosswalk.

Applicable dates (verified December 2026): prohibitions and AI literacy measures apply since 2 February 2025; obligations for general-purpose AI models since 2 August 2025; Art. 50 transparency obligations since 2 August 2026 (with a grace period until 2 December 2026 for machine-readable marking by generative systems placed on the market before 2 August 2026). Following Regulation (EU) 2026/1744 (Digital Omnibus on AI, in force since 27 July 2026), obligations for Annex III high-risk systems, including the FRIA under Art. 27, apply from 2 December 2027, and for Annex I systems from 2 August 2028. The amended Art. 4 requires measures to promote AI literacy rather than to ensure a specific level.

## 6.6  Integration with DPIA, IAMA and FRIA

The table shows how the elements required by each instrument are covered by one section of the IAIA template. Where an instrument is legally required (DPIA when GDPR Art. 35 applies; FRIA if a system is ever classified high-risk under Annex III and CBS deploys it as a body governed by public law), the relevant sections are completed to the full standard of that instrument and the DPO or AIGB sign-off required for it is obtained. Where it is not legally required, CBS still applies the IAMA questions as good practice for systems with public impact, in line with the Algoritmekader.

Table 6-3  Integration of assessment instruments

| IAIA section (AIMS-03-05) | ISO/IEC 42001 / 42005 | GDPR DPIA (Art. 35(7)) | IAMA | AI Act FRIA (Art. 27(1)) and classification |
|---|---|---|---|---|
| A Screening | Determining need and scope | DPIA threshold test (AP list, EDPB criteria) | Pre-scan | Prohibition and high-risk check |
| 1 System description | System information, lifecycle stage | Systematic description of processing | Part 2 – what (data and algorithm) | Description of deployer processes in which the system is used (a) |
| 2 Intended purpose and foreseeable misuse | Intended use, foreseeable misuse | Purposes of processing, legitimate interest | Part 1 – why (purpose, legal basis, values) | Period and frequency of use (b) |
| 3 Affected parties | Individuals, groups, society | Data subjects | Stakeholders, affected groups | Categories of persons and groups likely affected (c) |
| 4 Data | Data quality, provenance | Necessity and proportionality, data minimisation | Data sources, quality, bias | – |
| 5 Legal and AI Act classification | Applicable requirements | Lawful basis (Art. 6, 9 GDPR; CBS Act) | Legal basis | Risk classification; role |
| 6 Impact analysis | Impacts on individuals and society | Risks to rights and freedoms of data subjects | Part 4 – fundamental rights | Specific risks of harm (d) |
| 7 Mitigations and 8 residual impact | Mitigation and residual impact | Measures to address risks, safeguards | Mitigating measures, decision | Measures if risks materialise, incl. governance and complaints (f) |
| 9 Human oversight | Human oversight | – | Part 3 – how (implementation, human role) | Implementation of human oversight (e) |
| 10 Transparency | Information for interested parties | Information to data subjects | Accountability, communication | Notification to market surveillance authority (Art. 27(3)) |
| 11 Conclusion and sign-off | Approval, documentation | DPO advice; controller decision | Decision and responsibility | FRIA results recorded and notified |

Letters (a)–(f) refer to the elements listed in AI Act Art. 27(1). The FRIA template published by the AI Office should be used for the FRIA section once available [verify current status]. IAMA parts refer to the four parts of the IAMA questionnaire.

## 6.7  Review, approval and escalation

- The AI Risk and Ethics Officer reviews the completed IAIA for completeness, consistency with the risk scales and sound reasoning, within 10 working days.

- The DPO provides written advice on the DPIA module; the CISO and Head of Methodology confirm their sections.

- The AI System Owner signs the assessment as owner and submits it to the AIGB.

- The AIGB approves the IAIA, approves it with conditions, or rejects it. Conditions become actions in the treatment plan (AIMS-03-02 AI Risk Register and Treatment Plan).

- Escalation outside the regular cycle: a potential prohibited practice, a possible high-risk classification, a residual impact rated 20 or higher, or disagreement between the AI System Owner and the DPO or AI Risk and Ethics Officer is escalated to the AIGB chair within 5 working days.

## 6.8  Link with the AI risk register

Impacts and AI risks are linked in both directions. Each impact with a residual score of 5 or higher is transferred to AIMS-03-02 AI Risk Register and Treatment Plan as a risk (or linked to an existing risk ID), and the IAIA refers to the risk IDs. Conversely, when a risk assessment identifies consequences for individuals or society, the IAIA is updated. The impact ratings in the IAIA are the basis for the dimension (1) and (2) impact ratings in the risk register.

## 6.9  Documentation and retention (A.5.3)

- Each IAIA is a controlled document under AIMS-04-04 Control of Documented Information, identified as IAIA-[system ID]-[version] and stored in the AIMS repository [system to be confirmed].

- Version history shows every review, the trigger and the approval decision.

- Retention: for the life of the AI system plus [10] years, or longer where the CBS selection list under the Public Records Act requires [verify]. DPIA sections follow the same retention.

- Access: CBS Internal. A public summary is published for systems with public impact through the Algorithm Register and the CBS website, in accordance with AIMS-07-01 AI Transparency Procedure.

- The IAIA reference and date are recorded in AIMS-05-06 AI System Inventory.

## 6.10  Initial assessment programme

During AIMS implementation, the AI Risk and Ethics Officer plans the first integrated assessments as follows. Dates are relative to the start of implementation and are tracked as treatment action TA-06 in AIMS-03-02 AI Risk Register and Treatment Plan.

Table 6-4  Initial assessment programme

| System | Stage | Expected modules | Provisional AI Act position | Key questions for the assessment | Target |
|---|---|---|---|---|---|
| AI-001 Automated ISCO/NACE coding | Production | DPIA (free text), IAMA, environmental (light) | Not high-risk; CBS provider and deployer | Subgroup accuracy; classification revision; coder role | Q1 year 1 |
| AI-002 ML editing and imputation | Production | DPIA (register and survey microdata), IAMA | Not high-risk; CBS provider and deployer | Bias in small domains; explainability; trend breaks | Q2 year 1 |
| AI-003 Web-scraped CPI classification | Production | Data acquisition, IAMA (light) | Not high-risk; CBS provider and deployer | Drift; legality of scraping; CPI/HICP accuracy | Q2 year 1 |
| AI-004 Internal generative AI assistant | Pilot | DPIA, AI Act role, Art. 50, environmental | Not high-risk; CBS deployer; Art. 50 duties where content is published | Confidentiality of prompts; supplier terms; output verification | Q2 year 1 (before production) |
| AI-005 Public AI search/chat assistant | Planned | All modules incl. Art. 50, AI Act role (Art. 25), DPIA (chat logs) | Not high-risk; CBS deployer/integrator; Art. 50(1) applies | Accuracy of figures; neutrality; misuse; accessibility | Before design approval and before go-live |
| AI-006 Aerial/satellite image classification | Experimental | Screening; disclosure; environmental | Not high-risk; CBS developer | Disclosure risk; validation; energy use | Before production stage gate |

# 7  Records

| Record | Owner | Retention |
|---|---|---|
| Screening forms and quarterly screening list | AI Risk and Ethics Officer | Life of AI system + [10] years |
| Completed IAIAs with modules and sign-offs | AI System Owner | Life of AI system + [10] years |
| DPO advice | DPO | As per DPIA records |
| AIGB decisions | AIMS Manager (secretary of AIGB) | Permanent [verify] |
| Public summaries | Communications | As long as published |

# 8  Related documents

AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-05 AI System Impact Assessment Template; AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-02 AI Requirements and Design Template; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-04 AI Deployment and Release Procedure; AIMS-05-06 AI System Inventory; AIMS-06-01 Data Management for AI Procedure; AIMS-06-02 Data Quality and Provenance Standard; AIMS-07-01 AI Transparency Procedure; AIMS-08-02 Human Oversight Procedure; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-12-01 Regulatory Crosswalk.

## Open items

- Confirm retention periods against the CBS selection list.

- Confirm whether CBS has an existing DPIA template and procedure that this integrated template replaces or references.

- Check status of an AI Office FRIA template and of Commission guidelines on high-risk classification.

- Confirm consultation arrangements with the Works Council for systems affecting staff.
