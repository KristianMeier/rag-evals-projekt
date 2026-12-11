Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI Risk Management Methodology

AIMS-03-01

| Field | Value |
|---|---|
| Document ID | AIMS-03-01 |
| Title | AI Risk Management Methodology |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AI Risk and Ethics Officer |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clauses 6.1.1, 6.1.2, 6.1.3, 8.2, 8.3; Annex A (control selection); Annex C (guidance) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AI Risk and Ethics Officer | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose

This document sets out how Statistics Netherlands (CBS) identifies, analyses, evaluates, treats, monitors and communicates risks and opportunities related to its AI management system (AIMS) and to the individual AI systems in its portfolio. It defines the risk criteria that every other AIMS document uses, so that a likelihood, impact or risk rating means the same thing in an impact assessment, an incident report, an audit finding or a management review.

The methodology implements the planning requirements of ISO/IEC 42001 for addressing risks and opportunities, AI risk assessment and AI risk treatment, and the operational requirements to perform these assessments and treatments at planned intervals and when significant changes occur. It follows the risk management process of ISO 31000 and the AI-specific guidance of ISO/IEC 23894.

# 2  Scope

The methodology applies to:

- AIMS-level risks – risks that affect the ability of the AIMS to achieve its intended results, such as governance gaps, competence shortages or regulatory change;

- AI system-level risks – risks arising from the design, data, development, deployment, operation, use and retirement of each AI system in the inventory (AIMS-05-06 AI System Inventory), currently AI-001 to AI-006, whether CBS acts as developer/provider, deployer or both;

- Opportunities – positive effects of AI and of the AIMS that CBS wants to realise.

It covers all AI systems within the AIMS scope defined in AIMS-01-03 AIMS Scope Statement, including pilots and experiments. Experimental systems (such as AI-006) are assessed in proportion to their stage, but always before their outputs are used in any published statistic.

Information security risks continue to be managed under the CBS information security management system based on BIO2 and ISO/IEC 27001, and privacy risks under the GDPR/UAVG processes led by the DPO. This methodology does not duplicate those processes: it uses their results as input and records AI-specific risks that they do not cover (see section 6.1).

# 3  References

| Reference | Relevance |
|---|---|
| ISO/IEC 42001:2023, clauses 6.1.1–6.1.3 | Actions to address risks and opportunities; AI risk assessment; AI risk treatment and Statement of Applicability |
| ISO/IEC 42001:2023, clauses 8.2–8.3 | Performing AI risk assessments and AI risk treatment in operation |
| ISO/IEC 42001:2023, Annex A and Annex C | Reference control set; potential AI-related organisational objectives and risk sources (used as guidance, paraphrased) |
| ISO 31000:2018 | Principles, framework and process for risk management |
| ISO/IEC 23894:2023 | Guidance on AI risk management |
| ISO/IEC 42005:2025 | AI system impact assessment (input to risk analysis) |
| Regulation (EU) 2024/1689 (AI Act), as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI) | Risk classification, provider/deployer obligations, transparency (Art. 50) |
| GDPR / UAVG; CBS Act; Regulation (EC) No 223/2009; European Statistics Code of Practice | Legal and quality obligations that define impact criteria |
| BIO2 version 1.3 (Stcrt. 2026, 7416) | Government information security baseline; information security risk method |

# 4  Terms and definitions

Terms such as AI system, AI risk, risk owner, residual risk, impact assessment and risk appetite are defined in AIMS-00-02 Terms, Definitions and Abbreviations. In this document:

- Inherent risk – the risk level assessed taking into account controls that are already implemented and operating, but before additional treatment;

- Residual risk – the expected risk level after the planned treatment has been implemented;

- Risk statement – a description in the form "Because of [source/cause], [event] may occur, leading to [consequence for an impact dimension]".

# 5  Roles and responsibilities

| Role | Responsibilities in AI risk management |
|---|---|
| AI Governance Board (AIGB) | Approves this methodology and the risk appetite; decides on acceptance of High residual risks; monitors Critical risks until treated; approves the Statement of Applicability. |
| CBS Management Board / Director-General (DG) | Sets risk appetite through the AI Policy (AIMS-02-01 AI Policy); receives AIMS risk profile through management review (AIMS-10-03 Management Review Procedure). |
| AI Risk and Ethics Officer | Owns and maintains the methodology; facilitates and quality-checks assessments; maintains AIMS-03-02 AI Risk Register and Treatment Plan; co-signs acceptance of Medium risks; reports to the AIGB (second line). |
| AIMS Manager | Owns AIMS-level risks unless assigned otherwise; ensures risk actions are planned and resourced; links risk outcomes to objectives (AIMS-03-06 AI Objectives and Change Planning) and the SoA (AIMS-03-03 Statement of Applicability). |
| AI System Owner | Owns the risks of his or her AI system; ensures assessment and treatment are done; accepts Low risks and, together with the AI Risk and Ethics Officer, Medium risks. |
| AI Development Team | Provides technical input (model behaviour, data, test results); implements technical controls. |
| Head of Methodology | Assesses risks to statistical validity; performs or arranges independent validation as a treatment. |
| DPO and CISO | Provide privacy and security risk input; advise on treatment; the DPO advises on any DPIA, the CISO links to the BIO2 risk process. |
| Internal Audit function | Independently assesses the effectiveness of the risk process (third line), see AIMS-10-02 Internal Audit Procedure and Programme. |

# 6  Methodology

## 6.1  Principles and integration

CBS manages AI risk following the ISO 31000 principles: integrated, structured, customised, inclusive, dynamic, based on the best available information, attentive to human and cultural factors, and continually improved. In practice this means:

- One register, several feeders. AI risks are recorded in AIMS-03-02 AI Risk Register and Treatment Plan. Security and privacy risks that are specific to an AI system (for example model inversion or prompt leakage) are recorded there with a cross-reference to the ISMS or DPIA record, so that the AIGB sees the full AI risk profile.

- Impact assessment informs risk assessment. The integrated AI system impact assessment (AIMS-03-04 AI System Impact Assessment Procedure) identifies consequences for individuals, groups and society; these consequences are used to rate impact dimension (1) and (2) below.

- Same scales everywhere. The scales in section 6.4 are used unchanged in impact assessments, incident severity (S1–S4, see AIMS-05-05 AI Operation, Monitoring and Incident Procedure), audit findings and supplier assessments.

- Proportionality. The depth of analysis follows the stage and exposure of the system: an experimental model without published outputs needs less evidence than a public-facing assistant.

## 6.2  Process overview

| Step | Main activities | Output | Responsible |
|---|---|---|---|
| 1 Context | Define scope and objectives of the assessment; describe the AI system, its stage, intended purpose, stakeholders and existing controls; collect impact assessment results. | Assessment scope (section 1 of the risk worksheet) | AI System Owner, facilitated by AI Risk and Ethics Officer |
| 2 Identification | Identify risk sources, events and consequences using the source checklist (section 6.5), workshops, lessons from incidents and audits. | Draft risk statements | AI System Owner, AI Development Team, Head of Methodology, DPO, CISO |
| 3 Analysis | Rate likelihood and impact on the five dimensions using current controls; determine score. | Inherent L, I, score | Assessment team |
| 4 Evaluation | Compare with risk criteria and appetite; decide whether treatment is needed; set priority. | Rating and treatment decision | AI Risk and Ethics Officer |
| 5 Treatment | Select treatment option and controls; compare with Annex A; plan actions; estimate residual risk; obtain acceptance. | Treatment plan; SoA input; acceptance record | Risk owner; acceptance authority |
| 6 Monitoring and review | Track actions, key risk indicators and triggers; reassess periodically. | Updated register | Risk owner; AI Risk and Ethics Officer |
| 7 Communication and consultation | Involve stakeholders throughout; report to AIGB and management review. | Risk reports | AI Risk and Ethics Officer; AIMS Manager |

## 6.3  Establishing the context

Each assessment starts from the organisational context described in AIMS-01-01 Context Analysis and the interested parties and their requirements in AIMS-01-02 Interested Parties Register. For CBS, the context is shaped by four characteristics that the assessment team must keep in view:

- Statutory mandate and independence. CBS produces official statistics under the CBS Act and Regulation (EC) No 223/2009. Any AI risk that could compromise professional independence, impartiality or the perception of these is treated as a trust risk.

- Statistical confidentiality. CBS holds sensitive microdata from registers and surveys. Disclosure of data on identifiable persons or businesses is among the most serious consequences CBS can face.

- Quality commitments. Accuracy, reliability, coherence and comparability over time are core outputs. Errors or breaks in published series affect policy, wage and contract indexation and financial markets.

- Public sector position. CBS is an autonomous administrative authority within the Dutch government and part of the ESS. It is subject to public procurement law, the Public Records Act, BIO2 and government-wide policies such as the Algorithm Register and the government-wide position on generative AI (2025).

For each AI system, the context step records: the system ID and stage, the CBS role (provider/developer, deployer, integrator), the intended purpose and outputs, the statistics and users affected, data sources, suppliers involved, the existing controls, and the date and outcome of the latest impact assessment.

## 6.4  Risk criteria

### 6.4.1  Likelihood scale

Table 6-1  Likelihood scale

| Level | Descriptor | Guidance (event frequency or probability over the next 12 months or over the system lifetime, whichever is shorter) |
|---|---|---|
| 1 | Rare | Not expected to occur; could only happen in exceptional circumstances (< 5 %; less than once in 10 years). |
| 2 | Unlikely | Could occur but not expected; no known occurrence at CBS or comparable NSIs (5–20 %; once in 5–10 years). |
| 3 | Possible | Might occur; has occurred at comparable organisations or in tests (20–50 %; once in 2–5 years). |
| 4 | Likely | Will probably occur; has occurred at CBS or is observed in monitoring (50–80 %; about once a year). |
| 5 | Almost certain | Expected to occur or is already occurring (> 80 %; several times a year). |

For model performance risks, likelihood is based on evidence where available: validation results, drift monitoring, error rates in samples and incident history. When evidence is lacking, the assessment team rates one level higher and records the uncertainty.

### 6.4.2  Impact scale and dimensions

Impact is rated from 1 (Negligible) to 5 (Severe) on five dimensions. The impact of a risk is the highest rating across the dimensions; the dimension(s) that determine it are recorded in the register. Descriptors are given in Table 6-2 on the next page.

Table 6-2  Impact descriptors per dimension

| Level | (1) Individuals and fundamental rights | (2) Statistical quality and public trust | (3) Confidentiality and security | (4) Legal and regulatory | (5) Operational |
|---|---|---|---|---|---|
| 1 Negligible | No noticeable effect on any person or group. | Error within normal margins; no effect on published figures; no public attention. | No data exposed; minor control weakness without exploitation. | Minor deviation from internal rule; no external requirement affected. | Disruption < 1 day; no effect on release calendar. |
| 2 Minor | Limited, reversible inconvenience for a few individuals; no discrimination. | Small error in internal or provisional figures corrected before publication; isolated user question. | Non-sensitive internal information exposed internally; contained quickly. | Non-compliance with a guideline or policy (e.g. Algorithm Register entry late); no sanction. | Disruption 1–3 days or minor rework; one release slightly delayed. |
| 3 Moderate | Unequal treatment or privacy intrusion affecting a group, reversible; individuals not harmed materially. | Correction of a published figure without policy relevance; noticeable trend inconsistency; limited media attention. | Personal or confidential data of a limited number of units exposed to unauthorised internal staff or a trusted processor; no publication. | Breach of a legal requirement without sanction; formal question from supervisory authority (AP, CCS) or Eurostat. | Disruption up to 2 weeks; several releases delayed; significant extra cost. |
| 4 Major | Systematic discrimination or bias affecting a group in statistics used for policy; serious privacy harm to individuals. | Correction of a key indicator (e.g. CPI, unemployment) or unexplained trend break in a key series; national media attention; questions in Parliament. | Confidential microdata of many units disclosed externally, or identifiable disclosure in a publication; serious security breach. | Enforcement action, fine or formal complaint upheld; reportable breach to the AP; Eurostat compliance finding. | Disruption > 2 weeks of a statistical process; release cancelled; major unbudgeted cost. |
| 5 Severe | Irreversible harm or large-scale violation of fundamental rights. | Loss of confidence in CBS as an independent and reliable source; error in a figure with financial or legal effect (e.g. indexation); international reputational damage. | Large-scale public disclosure of confidential microdata; loss of trust of respondents and data suppliers. | Serious legal violation (e.g. prohibited AI practice, unlawful processing at scale); significant fines; personal liability of management. | Statutory output cannot be produced; prolonged loss of a critical system or supplier. |

### 6.4.3  Risk score, rating and heat map

Risk score = Likelihood × Impact. The score determines the rating: 1–4 Low, 5–9 Medium, 10–16 High, 20–25 Critical. Because scores are products of two integers from 1 to 5, the values 17–19 cannot occur.

Table 6-3  Heat map

| Likelihood \ Impact | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Severe |
|---|---|---|---|---|---|
| 5 Almost certain | 5 Medium | 10 High | 15 High | 20 Critical | 25 Critical |
| 4 Likely | 4 Low | 8 Medium | 12 High | 16 High | 20 Critical |
| 3 Possible | 3 Low | 6 Medium | 9 Medium | 12 High | 15 High |
| 2 Unlikely | 2 Low | 4 Low | 6 Medium | 8 Medium | 10 High |
| 1 Rare | 1 Low | 2 Low | 3 Low | 4 Low | 5 Medium |

Incident severity levels S1 (critical) to S4 (low) used in AIMS-05-05 AI Operation, Monitoring and Incident Procedure and AIMS-07-02 AI Incident Communication and External Reporting follow the same impact scale: S1 corresponds to impact 5, S2 to impact 4, S3 to impact 3 and S4 to impact 1–2.

### 6.4.4  Risk appetite

The CBS Management Board sets the following risk appetite for AI, in line with the AI Policy (AIMS-02-01 AI Policy) and the Responsible AI Principles (AIMS-02-03 Responsible AI Principles). The AIGB reviews it annually.

Table 6-4  AI risk appetite

| Dimension | Appetite | Statement |
|---|---|---|
| (1) Individuals and fundamental rights | Very low | CBS does not accept AI use that could discriminate against groups or intrude on privacy beyond what is necessary for statistical purposes. Statistical outputs are never used for decisions about individuals. |
| (2) Statistical quality and public trust | Low | CBS accepts AI-related changes in methods only when quality is at least equal to the existing method, validated independently and transparently communicated, including any break in series. |
| (3) Confidentiality and security | Very low | No AI use may put statistical confidentiality at risk. Confidential microdata are never processed by external AI services unless contractually and technically equivalent to CBS internal processing. |
| (4) Legal and regulatory | Very low | CBS complies with the AI Act, GDPR, CBS Act and ESS law; uncertain legal interpretations are resolved in favour of the more protective option. |
| (5) Operational | Moderate | CBS is willing to accept operational risk in pilots and experiments to gain efficiency and innovation benefits, provided outputs are not published before validation. |

Where a residual impact of 4 or 5 remains on a dimension with very low appetite, the acceptance authority in Table 6-5 records explicitly why the risk is still acceptable, and the AI Risk and Ethics Officer reports it to the AIGB in the next quarterly report. The acceptance authority itself does not change.

### 6.4.5  Acceptance authorities

Table 6-5  Acceptance authorities

| Rating (residual) | Who may accept | Conditions |
|---|---|---|
| Low (1–4) | AI System Owner (AIMS Manager for AIMS-level risks) | Recorded in the register; reviewed at least annually. |
| Medium (5–9) | AI System Owner with AI Risk and Ethics Officer | Both sign; rationale recorded; reviewed at least every six months. |
| High (10–16) | AIGB | Decision minuted with rationale, conditions and review date; reviewed at least quarterly. |
| Critical (20–25) | Not acceptable | Must be treated. The AI System Owner proposes immediate measures (including suspension) within 10 working days; the AIGB is informed at once and monitors until the risk is reduced to High or lower. |

## 6.5  Risk identification

Risks are identified in structured workshops at each lifecycle stage gate (AIMS-05-01 AI System Lifecycle Procedure), from impact assessments, monitoring and incident reports (AIMS-05-05 AI Operation, Monitoring and Incident Procedure), concerns raised under AIMS-02-04 AI Concern Reporting Procedure, audit findings and supplier assessments. The team works through the checklist below, which paraphrases the objectives and risk sources suggested in Annex C of ISO/IEC 42001 and adds CBS-specific sources.

| Category | What to consider (prompts for the assessment team) | Typical CBS examples |
|---|---|---|
| Objectives to protect (Annex C guidance) |  |  |
| Accountability | Is it clear who is answerable for outputs and decisions throughout the lifecycle? | Ownership of a supplier model in AI-004 |
| AI expertise | Do the people involved have sufficient interdisciplinary knowledge? | Few staff able to maintain AI-002 |
| Data availability and quality | Are training, validation and production data fit for purpose and representative? | Coded training set for AI-001 is old |
| Environmental impact | What are the energy and resource effects of training and use? | GPU training for AI-006 |
| Fairness | Could the system treat groups unequally or produce biased estimates? | Lower coding accuracy for some groups |
| Maintainability | Can the system be modified, retrained and corrected over time? | Undocumented feature pipelines |
| Privacy | Could personal data be misused, inferred or disclosed? | Free-text answers with names |
| Robustness and reliability | Does performance hold when inputs change or are unusual? | Website changes in AI-003 |
| Safety | Could the system cause harm to people or the environment? | Limited for CBS; consider psychological harm in AI-005 |
| Security | Is the system protected against AI-specific attacks? | Prompt injection in AI-005 |
| Transparency and explainability | Can stakeholders understand how outputs are produced? | Explaining ML imputations to users |
| Risk sources (Annex C guidance) |  |  |
| Complexity of environment | Is the operating domain open-ended or changing? | Open questions from the public (AI-005) |
| Lack of transparency | Is the model opaque to users or to CBS itself? | Closed third-party LLM |
| Level of automation | How much is done without human involvement? | Auto-coding above a confidence threshold |
| Machine learning specifics | Data drift, concept drift, overfitting, data poisoning | Classification revisions (AI-001) |
| Hardware and software issues | Infrastructure, dependencies, supply chain | Open-source library vulnerabilities |
| Life cycle issues | Weak design, validation, deployment or retirement practices | Pilot moved to production without gate |
| Technology readiness | Is the technique mature for the intended use? | Experimental computer vision (AI-006) |
| CBS-specific sources |  |  |
| Disclosure of confidential microdata | Through prompts, model memorisation, outputs, logs or supplier access | AI-004 prompts; AI-001/002 models |
| Bias in statistical estimates | Systematic error in aggregates, small domains or distributions | AI-002 imputation |
| Trend breaks in published series | Method change or retraining alters series over time | Switch to ML editing |
| Dependence on third-party models | Model changes, lock-in, location of processing, foreign access | LLM API (AI-004, AI-005) |
| Perceived loss of independence | Outputs that appear partisan or influenced by a supplier | Chatbot answers on political topics |

Each risk is written as a risk statement and linked to one or more AI systems, or marked AIMS-wide.

## 6.6  Risk analysis

For each risk statement the assessment team:

- identifies the existing controls that are implemented and effective (with evidence, e.g. a validation report or contract clause);

- rates the likelihood of the risk event with those controls in place, using Table 6-1 and available evidence;

- rates the impact on each of the five dimensions using Table 6-2, considering the worst credible consequence, not the worst imaginable one, and using the impact assessment for dimensions (1) and (2);

- takes the highest dimension rating as the impact score and records the leading dimension(s);

- calculates the inherent score and rating and records the level of confidence (high, medium, low) in the analysis.

Where a risk has several plausible scenarios with different likelihood and impact (for example a frequent small coding error versus a rare large bias), they are recorded as separate risks.

## 6.7  Risk evaluation

The AI Risk and Ethics Officer compares each rating with the acceptance criteria and the risk appetite. Risks rated Medium or higher are treated unless the risk owner can demonstrate that the risk is already within appetite. Treatment priority follows the rating and, within a rating, the impact score. Critical risks block go-live or continued operation until treated; High risks block go-live of a new system unless the AIGB explicitly accepts them.

## 6.8  Risk treatment

### 6.8.1  Treatment options

| Option | Meaning at CBS | Example |
|---|---|---|
| Avoid | Do not start or stop the activity, or remove the risky feature. | Do not allow the public assistant to calculate new figures; it may only quote published StatLine values. |
| Modify | Reduce likelihood and/or impact through controls (technical, organisational, human oversight). | Confidence threshold plus manual coding for AI-001. |
| Share | Transfer part of the risk through contracts or cooperation; accountability stays with CBS. | Supplier contract with no-training and EU processing clauses for AI-004. |
| Retain | Accept the residual risk by informed decision of the right authority. | Accept Medium residual risk of drift for AI-003 with monthly monitoring. |

### 6.8.2  Selecting controls and comparing with Annex A

Controls are selected in four steps so that no necessary control is overlooked:

- Design – the risk owner and AI Risk and Ethics Officer determine the controls needed to bring the risk within appetite, from any source: CBS policies, BIO2 measures, ISO/IEC 23894 guidance, statistical quality standards or specific technical measures.

- Compare – each selected control is mapped to the Annex A control(s) of ISO/IEC 42001 it implements. The team then walks through all Annex A controls and asks for each one whether it is relevant to the risks identified. Annex A controls that are relevant but not yet selected are added, or the reason for not adding them is recorded.

- Record – controls are recorded in the register with their Annex A reference and the CBS document that implements them (for example A.6.2.4 – AIMS-05-03).

- Consolidate – the AI Risk and Ethics Officer prepares, at least each quarter, a consolidated list of all Annex A controls referenced in the register, with the risk IDs that justify them. This list is the input for the Statement of Applicability (AIMS-03-03 Statement of Applicability), maintained by the AIMS Manager. Annex A controls that no risk requires but that CBS includes for other reasons (legal obligation, policy, interested party requirement) are marked as such; controls excluded must have a documented justification.

Additional controls not in Annex A (for example statistical disclosure control or bridging studies for trend breaks) are recorded in the register and in the SoA as CBS-specific controls.

### 6.8.3  Treatment plan and residual risk

For each risk requiring treatment, the risk owner prepares actions with an action owner, due date, required resources and success criteria. The team estimates the residual likelihood and impact assuming the actions are effective. The treatment plan in AIMS-03-02 AI Risk Register and Treatment Plan is approved together with the acceptance of residual risk by the authority in Table 6-5. Treatment actions that need budget or staff are included in the planning and control cycle and, where they support AI objectives, in AIMS-03-06 AI Objectives and Change Planning.

After implementation, the AI Risk and Ethics Officer checks whether the controls work as intended (for example through V&V evidence, monitoring data or audit) before the status is set to Treated. If residual risk remains above appetite, further treatment is planned.

## 6.9  Opportunities

Planning under clause 6.1.1 includes opportunities. Opportunities are identified in the same workshops and recorded in a separate table in AIMS-03-02 AI Risk Register and Treatment Plan. Each opportunity is described with its expected benefit (efficiency, timeliness, new outputs, reduced response burden, accessibility, reputation), its owner, the actions needed to realise it, and the AI objective it supports. Opportunities are rated qualitatively (high, medium, low benefit) and reviewed together with risks. Pursuing an opportunity that requires a new or changed AI system always triggers an impact screening and risk assessment.

## 6.10  Monitoring, review and reassessment

| Trigger or interval | Required action | Lead |
|---|---|---|
| New AI system or new use case (including pilots and procurement of AI services) | Full risk assessment before the design stage gate, updated before deployment | AI System Owner |
| Significant change: new model or technique, retraining with new data source, new user group, change of supplier or model version, change of CBS role, change in intended purpose | Reassessment of affected risks before release (AIMS-05-04 AI Deployment and Release Procedure) | AI System Owner |
| Incident of severity S1 or S2, or a recurring S3 | Reassessment within 20 working days after containment | AI System Owner with AI Risk and Ethics Officer |
| New or amended regulation, guidance or standard (e.g. AI Act guidelines, national supervision, BIO2 revision) | Impact analysis on register and methodology within 3 months | AIMS Manager |
| Audit finding, concern report or supplier notification | Review of related risks | Risk owner |
| Periodic | Critical and High: quarterly; Medium: six-monthly; Low: annually; full register review annually before management review | AI Risk and Ethics Officer |

Key risk indicators are defined for High and Critical risks where possible (for example share of records auto-coded below threshold, drift statistics, number of blocked prompts containing confidential data). They are reported through AIMS-10-01 AIMS Monitoring and KPI Framework.

## 6.11  Communication, consultation and reporting

- The AI Risk and Ethics Officer reports the risk profile to the AIGB every quarter: changes, new High and Critical risks, overdue actions and acceptance requests.

- The annual risk summary is an input to management review (AIMS-10-03 Management Review Procedure).

- Risk owners consult the DPO, CISO and Head of Methodology on risks in their domain; the Works Council and staff representatives are consulted where AI affects work (e.g. AI-001 coding staff, AI-004 users), in line with AIMS-04-03 AIMS Communication Plan.

- Information for external parties about risks and mitigations is given through AIMS-07-01 AI Transparency Procedure and the Algorithm Register; the content of the register itself is CBS Internal.

# 7  Records

| Record | Location | Retention |
|---|---|---|
| AI risk register and treatment plan | AIMS-03-02 AI Risk Register and Treatment Plan (controlled register) | Life of AIMS; versions per AIMS-04-04 Control of Documented Information |
| Risk assessment worksheets and workshop notes | AIMS document repository [system to be confirmed] | Life of AI system + [7] years [verify with CBS selection list under Public Records Act] |
| Acceptance decisions | AIGB minutes; register | As above |
| Consolidated Annex A control list (SoA input) | AIMS repository | Life of AIMS |
| Quarterly risk reports | AIGB records | As above |

# 8  Related documents

- AIMS-01-01 Context Analysis; AIMS-01-02 Interested Parties Register; AIMS-01-03 AIMS Scope Statement

- AIMS-02-01 AI Policy; AIMS-02-02 AI Governance Roles and Responsibilities; AIMS-02-03 Responsible AI Principles; AIMS-02-04 AI Concern Reporting Procedure

- AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-03 Statement of Applicability; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-05 AI System Impact Assessment Template; AIMS-03-06 AI Objectives and Change Planning

- AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-04 AI Deployment and Release Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory

- AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-10-01 AIMS Monitoring and KPI Framework; AIMS-10-02 Internal Audit Procedure and Programme; AIMS-10-03 Management Review Procedure; AIMS-12-01 Regulatory Crosswalk

## Open items

- Retention period for risk records to be confirmed against the CBS selection list (Public Records Act).

- Name of the AIMS document repository to be confirmed.

- Percentages in the likelihood scale to be calibrated with the CBS enterprise risk management framework [if one exists – confirm].

- Consultation arrangements with the Works Council to be confirmed.
