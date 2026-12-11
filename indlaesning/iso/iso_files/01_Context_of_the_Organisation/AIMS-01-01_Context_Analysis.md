Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-01-01 Context Analysis

| Document ID | AIMS-01-01 |
|---|---|
| Title | Context Analysis |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 4.1 (understanding the organisation and its context); input to 6.1 and 6.2 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This document records the external and internal issues that are relevant to the purpose of Statistics Netherlands (CBS) and that affect its ability to achieve the intended results of its AI management system (AIMS). It also records the roles CBS takes for each AI system, the decision on whether climate change is a relevant issue, and how the issues feed into risk management and AI objectives. It implements clause 4.1 of ISO/IEC 42001:2023.

# 2 Scope

The analysis covers CBS as a whole (The Hague, Heerlen and Bonaire) and all AI systems in the AI use-case portfolio AI-001 to AI-006, as recorded in AIMS-05-06 AI System Inventory. It reflects the situation on 10 December 2026. Interested parties and their requirements are recorded separately in AIMS-01-02 Interested Parties Register.

# 3 References

- ISO/IEC 42001:2023 clause 4.1, including the requirement to determine CBS's roles relative to AI systems and the guidance in Annex B and Annex C (organisational objectives and risk sources).

- ISO/IEC 22989 (AI stakeholder roles); ISO/IEC 23894 (AI risk management context).

- Regulation (EU) 2024/1689 (EU AI Act) as amended by Regulation (EU) 2026/1744; CBS Act; Regulation (EC) No 223/2009; European Statistics Code of Practice (2017 edition).

# 4 Terms

Terms and abbreviations are defined in AIMS-00-02 Terms, Definitions and Abbreviations.

# 5 Roles and responsibilities

| Role | Responsibility for this document |
|---|---|
| AIMS Manager | Owns and maintains the analysis; organises the annual review workshop; transfers new issues to the risk register and objectives process. |
| AI Risk and Ethics Officer | Checks that each issue with a risk consequence is reflected in AIMS-03-02 AI Risk Register and Treatment Plan; advises on fundamental-rights and ethical issues. |
| AI System Owners | Confirm the role determination for their AI system and report changes (for example a new supplier or a change of intended purpose). |
| DPO / FG, CISO, Head of Methodology | Provide input on privacy, information security and statistical-quality issues. |
| AI Governance Board (AIGB) | Approves the analysis and the role determinations; decides on escalation of strategic issues to the CBS Management Board. |
| CBS Management Board | Considers the analysis as input to management review under AIMS-10-03 Management Review Procedure. |

# 6 Context analysis

## 6.1 CBS and the purpose of its AIMS

### 6.1.1 Organisation

CBS is an autonomous administrative authority (ZBO) with its own legal personality, established under the CBS Act. Its statutory task is to carry out statistical research for practice, policy and science and to publish the results. The Minister of Economic Affairs is responsible for the system and the budget contribution; CBS determines what and how it publishes independently. The Central Commission for Statistics (CCS) supervises the independence, quality, relevance and continuity of the statistical programme. CBS is a member of the European Statistical System (ESS) and produces European statistics under Regulation (EC) No 223/2009.

CBS operates from The Hague and Heerlen and has an office in Bonaire for statistics on the Caribbean Netherlands. It has approximately [number] employees [confirm]. Its products include StatLine, the national accounts, price, labour and population statistics, and remote access to microdata for authorised researchers.

### 6.1.2 Why CBS runs an AIMS

CBS uses AI to make statistical production faster and more consistent (coding, editing and imputation, price classification), to explore new data sources (aerial and satellite images) and to support staff and users (generative AI assistants). The value of official statistics depends entirely on public trust. An AI error that is not detected could bias a headline statistic, expose confidential data or undermine perceived independence. CBS therefore manages AI through a certifiable management system so that:

- AI use stays consistent with the European Statistics Code of Practice, in particular professional independence, statistical confidentiality and accuracy;

- legal obligations under the EU AI Act, GDPR/UAVG, the CBS Act and Dutch government frameworks (Algorithm Register, Algorithm Framework, BIO2) are met and can be demonstrated;

- risks and impacts are assessed in the same way for every AI system, with clear accountability;

- AI governance is integrated with the existing information security, privacy, quality and archiving systems instead of creating a parallel bureaucracy.

### 6.1.3 AI use-case portfolio

The AIMS currently covers six AI systems. Their stage determines how much evidence is expected (see AIMS-05-01); all are recorded in AIMS-05-06 AI System Inventory.

| ID | AI system | Technique | Stage | Statistics or users affected |
|---|---|---|---|---|
| AI-001 | Automated coding of free-text survey answers to ISCO and NACE | Supervised ML text classification | Production | Labour force, education and business statistics using occupation and activity codes |
| AI-002 | ML-based editing and imputation of survey and register data | Gradient boosting / ML imputation | Production | Multiple social and economic statistics; national accounts inputs |
| AI-003 | Classification of web-scraped product data for the CPI | ML classification | Production | Consumer Price Index and HICP (European statistic) |
| AI-004 | Internal generative AI assistant for staff | Third-party LLM via API | Pilot | CBS staff (drafting, coding support); indirect effect on publications |
| AI-005 | Public-facing AI search/chat assistant for CBS website and StatLine | LLM with retrieval (RAG) | Planned | General public, media, policy makers, students |
| AI-006 | Classification of aerial/satellite images for land-use statistics | Computer vision (deep learning) | Experimental | Land-use and environmental statistics (future) |

Provisional EU AI Act classification: none of the systems is assumed to be high-risk; AI-004 and AI-005 have transparency obligations under Article 50. Each classification is confirmed through the impact assessment in AIMS-03-04 AI System Impact Assessment Procedure.

The intended results of the AIMS are: (1) no AI-caused loss of statistical quality or confidentiality that reaches published statistics; (2) demonstrable compliance with applicable AI requirements; (3) transparent use of AI towards the public; and (4) responsible scaling of AI benefits. These intended results are the basis for AI objectives in AIMS-03-06 AI Objectives and Change Planning.

## 6.2 External issues

External issues are analysed with PESTLE. Each issue has an ID used in the risk register and objectives. The "Effect" column states whether the issue mainly creates a risk (R), an opportunity (O) or a requirement (Q).

| ID | Issue | Effect on the AIMS | Type |
|---|---|---|---|
| CTX-E01 | Political – CBS's professional independence is protected by law and monitored by the CCS and ESS peer reviews. Political interest in AI and in "faster statistics" is growing. | AI must not create any appearance that outputs can be steered. Choices on AI methods remain with CBS methodologists and the DG. | Q/R |
| CTX-E02 | Political – Dutch government policy on responsible algorithm use: Algorithm Register, Algorithm Framework (Algoritmekader), IAMA, government-wide vision on generative AI. | Registration of impactful algorithms; IAMA where fundamental rights may be affected; alignment with government-wide position on generative AI tools. | Q |
| CTX-E03 | Economic – Pressure on public budgets and the multi-year budget contribution from the Ministry of Economic Affairs; cost of cloud compute and LLM licences. | AI must show measurable efficiency or quality benefits; dependency on a single supplier creates cost and exit risk. | R/O |
| CTX-E04 | Economic – Concentrated market for foundation models and cloud services, mostly non-EU. | Supplier lock-in, data location and digital-sovereignty concerns for AI-004 and AI-005. | R |
| CTX-E05 | Social – Trust in institutions and in statistics; public concern about government algorithms following the childcare benefits scandal. | Any AI incident at a government body attracts strong media and parliamentary attention. Transparency and human oversight are essential. | R |
| CTX-E06 | Social – Falling survey response rates and higher respondent burden. | Opportunity for AI to reduce burden (for example shorter questionnaires with automated coding) but also pressure to rely more on AI-imputed data. | O/R |
| CTX-E07 | Social – Users increasingly expect conversational access to statistics. | Drives AI-005; risk of hallucinated figures attributed to CBS. | O/R |
| CTX-E08 | Technological – Rapid development of generative AI and LLMs; frequent model updates by suppliers. | Uncontrolled change in third-party models (AI-004, AI-005) can change behaviour without CBS action; need for change control and re-validation. | R/O |
| CTX-E09 | Technological – New data sources (web data, scanner data, satellite imagery) and methods for official statistics promoted by Eurostat and UNECE. | Supports AI-003 and AI-006; requires methodological validation before use in official figures. | O |
| CTX-E10 | Technological – New attack types on AI (prompt injection, data poisoning, model inversion). | Security requirements for AI systems, especially public-facing AI-005, under the ISMS and BIO2. | R |
| CTX-E11 | Legal – EU AI Act. Prohibitions and AI literacy measures apply since February 2025; transparency obligations (Art. 50) apply since 2 August 2026, with a grace period to 2 December 2026 for machine-readable marking of generated content by systems already on the market. High-risk obligations for Annex III systems were deferred by the Digital Omnibus on AI (Regulation (EU) 2026/1744, in force 27 July 2026) to 2 December 2027. Article 4 now requires measures to support AI literacy. | Classification of each AI system; Art. 50 duties for AI-004 and AI-005; AI literacy measures in AIMS-04-02 AI Competence and Literacy Programme; monitoring of further amendments and guidelines. | Q |
| CTX-E12 | Legal – Dutch implementation act for the AI Act (Uitvoeringswet AI-verordening) was consulted in April 2026 and is not yet in force [verify]. The Dutch Data Protection Authority (AP) is proposed as central market surveillance authority, with RDI in a coordinating role. | CBS must be ready for supervision by the AP on both GDPR and AI Act grounds. | Q |
| CTX-E13 | Legal – GDPR/UAVG, CBS Act confidentiality provisions, Regulation 223/2009 Art. 20, Public Records Act, Open Government Act (Woo). | Lawful basis and purpose limitation for using personal data in AI; DPIA; no disclosure through AI outputs; retention of AI records. | Q |
| CTX-E14 | Legal – BIO2 version 1.3 (published March 2026) and the Cybersecurity Act (Cbw, in force 15 August 2026), which makes relevant BIO2 measures mandatory for government entities in scope [verify whether CBS is in Cbw scope]. | AI systems must meet BIO2 security measures through the ISMS. | Q |
| CTX-E15 | Legal – Whistleblower Protection Act (Wbk); EU AI Act Art. 87 extends whistleblower protection to reports of AI Act infringements. The Wbk is being evaluated in 2026 [verify outcome]. | Concern reporting procedure must align with statutory channel; see AIMS-02-04 AI Concern Reporting Procedure. | Q |
| CTX-E16 | Legal / ESS – ESS cooperation, Eurostat guidance and peer reviews; ESS work on AI and machine learning for official statistics. | CBS AI methods for European statistics must be explainable to Eurostat and peers; opportunity to share methods. | Q/O |
| CTX-E17 | Environmental – Energy and water use of AI training and inference, especially LLMs and deep learning; government sustainability goals. | Climate change determined to be a relevant issue (see the climate change section below). Proportionality of model choice and energy reporting. | R/Q |

## 6.3 Internal issues

| ID | Issue | Effect on the AIMS | S/W |
|---|---|---|---|
| CTX-I01 | Rich, high-quality data assets (registers, surveys, web and scanner data) and long experience with statistical disclosure control. | Strong basis for trustworthy AI; also a high-value target requiring strict access control. | S |
| CTX-I02 | Strong methodological expertise and an independent methodology function (Head of Methodology). | Natural second line for statistical validity of AI; supports independent validation under AIMS-05-03 AI Verification and Validation Procedure. | S |
| CTX-I03 | Mature management systems for information security (ISMS based on ISO/IEC 27001 and BIO), privacy (DPO), statistical quality and archiving [confirm current certifications]. | AIMS can reuse processes (risk, audit, document control, incident handling); interfaces must be clear. | S |
| CTX-I04 | Culture of quality and professional caution. | Supports careful AI introduction; may slow adoption and encourage informal workarounds (for example personal use of public chatbots). | S/W |
| CTX-I05 | Shortage and turnover of ML engineering and MLOps skills; AI knowledge concentrated in a small team. | Key-person risk for AI-001 to AI-003; need for competence and literacy programme AIMS-04-02 AI Competence and Literacy Programme. | W |
| CTX-I06 | Legacy IT in parts of statistical production; limited standard MLOps tooling (model registry, monitoring) [confirm]. | Manual deployment and monitoring increase error risk; drives requirements in AIMS-05-04 AI Deployment and Release Procedure and AIMS-05-05 AI Operation Monitoring and Incident Procedure. | W |
| CTX-I07 | AI systems developed historically as innovation projects, with uneven documentation. | Production systems AI-001 to AI-003 need retrospective documentation and impact assessment. | W |
| CTX-I08 | Decentralised business ownership across statistical divisions. | Clear AI System Owner per system is required; risk of unclear accountability between IT and business. | W |
| CTX-I09 | Generative AI pilot (AI-004) with growing staff demand. | Need for an acceptable use policy AIMS-08-01 AI Acceptable Use Policy and controls on confidential data in prompts. | O/W |
| CTX-I10 | Multi-site organisation including Bonaire (Caribbean Netherlands), where some legal provisions differ. | Scope and applicability of controls must be confirmed for Bonaire [verify applicability of GDPR vs. Wbp BES]. | W |
| CTX-I11 | Works Council and staff interest in the effect of AI on jobs and working practices. | Consultation on AI-004 and workplace AI; communication through AIMS-04-03 AIMS Communication Plan. | Q |
| CTX-I12 | Financial and procurement processes not yet tailored to AI services (model change, data use by suppliers). | AI procurement requirements needed in AIMS-09-02 AI Procurement Requirements Checklist. | W |

S = strength, W = weakness, O = opportunity, Q = requirement.

## 6.4 CBS roles relative to AI systems

Clause 4.1 requires CBS to determine its role for each AI system. Roles are recorded using both the ISO/IEC 22989 stakeholder roles and the EU AI Act operator roles. The table confirms the provisional roles from the shared AI use-case portfolio and notes where the impact assessment under AIMS-03-04 AI System Impact Assessment Procedure must confirm or refine them.

| ID | AI system | ISO/IEC 22989 roles | EU AI Act role | Data provider role | Notes and consequences |
|---|---|---|---|---|---|
| AI-001 | Automated coding of free-text survey answers to ISCO and NACE | AI producer, AI provider, AI customer (user) | Provider (in-house development put into service for own use) and deployer | CBS supplies survey and register training data | Respondents are AI subjects. Not high-risk (statistical purpose, no decisions about individuals) – to confirm in AIMS-03-05 AI System Impact Assessment Template. |
| AI-002 | ML-based editing and imputation of survey and register data | AI producer, AI provider, AI customer | Provider and deployer | CBS supplies microdata | Imputed values flow into official figures; statistical bias is the main impact. Not high-risk – to confirm. |
| AI-003 | Classification of web-scraped product data for the CPI | AI producer, AI provider, AI customer | Provider and deployer | CBS acquires third-party web data | Website terms, robots.txt and data acquisition legality to be checked under AIMS-06-01 Data Management for AI Procedure. CPI is a high-profile indicator. |
| AI-004 | Internal generative AI assistant for staff | AI customer; supplier is AI provider and AI producer of the GPAI model | Deployer (supplier is provider) | CBS staff may enter data in prompts | Art. 50 transparency relevant (AI-generated text used in publications). If CBS builds and brands its own interface, it may become provider of the AI system – to confirm. |
| AI-005 | Public-facing AI search/chat assistant for CBS website and StatLine | AI customer and integrator (AI partner); supplier provides the GPAI model | Deployer and integrator (provisional) | CBS supplies StatLine and website content for retrieval | Because CBS will put the assistant into service under its own name, it is likely to be the provider of the AI system under Art. 3(3), with Art. 50(1) duty to inform users. Role must be confirmed before release. |
| AI-006 | Classification of aerial/satellite images for land-use statistics | AI producer (developer) | Developer; not yet put into service | CBS acquires imagery from [supplier/Kadaster – confirm] | Research and development activity before putting into service may fall outside AI Act obligations [verify]. AIMS controls apply proportionately. |

In addition, CBS acts as a data provider to external researchers through remote access. Where researchers train AI models on CBS microdata, CBS remains responsible for confidentiality of outputs; this is addressed in AIMS-06-01 Data Management for AI Procedure and AIMS-09-01 AI Supplier and Customer Management Procedure. CBS does not currently act as a provider of AI systems to external customers; if that changes (for example a coding service offered to other ESS members) the role table must be updated.

## 6.5 Climate change

CBS has determined that climate change is a relevant issue for the AIMS, for two reasons. First, AI training and inference consume energy and water, and CBS has public sustainability commitments as a government body (CTX-E17). Second, CBS produces statistics used for climate and environmental policy; AI-006 (land-use statistics) contributes directly. The AIMS addresses this through the sustainability principle in AIMS-02-03 Responsible AI Principles, compute and energy information in AIMS-04-01 AI Resources Documentation, model-selection criteria in AIMS-05-02 AI Requirements and Design Template and supplier questions in AIMS-09-02 AI Procurement Requirements Checklist. [Verify whether the ISO climate action amendment applies to the edition of ISO/IEC 42001 used for certification.]

## 6.6 How issues feed into risk management and objectives

Each issue is linked to one or more AIMS risk themes. The AI Risk and Ethics Officer ensures that every issue marked R or Q is covered by at least one risk entry in AIMS-03-02 AI Risk Register and Treatment Plan, assessed with the shared likelihood and impact scales of AIMS-03-01 AI Risk Management Methodology. Opportunities (O) are considered in AIMS-03-06 AI Objectives and Change Planning. The table gives the current mapping; the risk IDs themselves are assigned by AIMS-03-02.

| Risk theme / objective area | Source issues | Where addressed |
|---|---|---|
| Statistical bias or error from AI reaching published statistics | CTX-E05, CTX-E06, CTX-I06, CTX-I07 | AIMS-03-02, AIMS-05-03, AIMS-05-05; objective on validation coverage in AIMS-03-06 |
| Disclosure of confidential microdata through AI (training, prompts, outputs) | CTX-E13, CTX-I01, CTX-I09 | AIMS-03-02, AIMS-06-01, AIMS-08-01 |
| Perceived loss of professional independence | CTX-E01, CTX-E04 | AIMS-02-03, AIMS-03-04, AIMS-07-01 |
| Non-compliance with EU AI Act, GDPR or Dutch algorithm requirements | CTX-E02, CTX-E11, CTX-E12, CTX-E13 | AIMS-03-02, AIMS-12-01, AIMS-05-06 |
| Uncontrolled supplier model change and lock-in | CTX-E03, CTX-E04, CTX-E08, CTX-I12 | AIMS-09-01, AIMS-09-02, AIMS-05-04 |
| Security attacks on AI systems | CTX-E10, CTX-E14 | AIMS-03-02; ISMS |
| Hallucinated or misleading information attributed to CBS | CTX-E07, CTX-E08 | AIMS-03-02, AIMS-07-01, AIMS-08-02 |
| Skills shortage and key-person dependency | CTX-I05, CTX-I08 | AIMS-04-02; objective on competence in AIMS-03-06 |
| Environmental footprint of AI | CTX-E17 | AIMS-04-01; objective on energy transparency in AIMS-03-06 |
| Opportunities: respondent burden reduction, new data sources, user access | CTX-E06, CTX-E07, CTX-E09 | AIMS-03-06 |

## 6.7 Key conclusions

The context analysis leads to the following conclusions for top management and the AIGB:

- Trust is CBS's most important asset and its most exposed point. The AIMS should give priority to controls that prevent AI-caused errors in published figures and disclosure of confidential data (CTX-E05, CTX-E13).

- The three production systems (AI-001 to AI-003) were built before the AIMS existed. Retrospective impact assessments and independent validation are the first implementation priority (CTX-I07).

- AI-005 carries the highest external exposure. Its EU AI Act role (deployer or provider) and Article 50 duties must be settled before any release decision (CTX-E07, CTX-E11).

- Generative AI depends on a small number of non-EU suppliers. Contract terms on data use, model change and exit are essential (CTX-E04, CTX-E08).

- Regulatory dates have shifted: high-risk obligations moved to December 2027, but transparency and AI literacy duties already apply. The AIMS should not wait for the Dutch implementation act (CTX-E11, CTX-E12).

- Skills and tooling are the main internal constraints; they should be addressed through AI objectives and resource planning (CTX-I05, CTX-I06).

## 6.8 Review

The AIMS Manager reviews this analysis at least once a year, before the management review under AIMS-10-03 Management Review Procedure, and also when any of the following occurs:

- a new AI system is proposed, or an existing system changes stage, intended purpose or supplier;

- a relevant law, delegated act, guideline or standard is adopted or amended (for example entry into force of the Dutch AI Act implementation act);

- a significant AI incident (severity S1 or S2), audit finding or ESS peer review recommendation;

- a change in CBS organisation, strategy or budget that affects AI.

Changes to role determinations are approved by the AIGB. Other updates are approved by the AIMS Manager and reported to the AIGB.

# 7 Records

- Approved versions of this document (retained under AIMS-04-04 Control of Documented Information).

- Minutes of the annual context review workshop and AIGB approval.

- Evidence of transfer of issues to AIMS-03-02 and AIMS-03-06.

# 8 Related documents

AIMS-00-01 AIMS Manual; AIMS-00-02 Terms, Definitions and Abbreviations; AIMS-01-02 Interested Parties Register; AIMS-01-03 AIMS Scope Statement; AIMS-02-01 AI Policy; AIMS-03-01 AI Risk Management Methodology; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-06 AI Objectives and Change Planning; AIMS-05-06 AI System Inventory; AIMS-12-01 Regulatory Crosswalk.
