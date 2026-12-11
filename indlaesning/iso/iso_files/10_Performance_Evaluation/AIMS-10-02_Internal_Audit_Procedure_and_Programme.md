Statistics Netherlands (CBS) – AI Management System (ISO/IEC 42001:2023)

Internal Audit Procedure and Programme

| Document ID | AIMS-10-02 |
|---|---|
| Title | Internal Audit Procedure and Programme |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | Internal Audit function |
| Approver (role) | Director-General (DG) |
| Classification | CBS Internal |
| Date | 2026-12-10 |
| ISO/IEC 42001 reference | Clause 9.2 (internal audit: 9.2.1 general, 9.2.2 audit programme); ISO 19011 guidance |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 2026-12-10 | AIMS Manager | First draft prepared in Session 5 (integration session) of the AIMS documentation project. |

# Purpose

This procedure describes how CBS plans and performs internal audits of its AI Management System (AIMS) to determine whether the AIMS conforms to CBS’s own requirements and to ISO/IEC 42001:2023, and whether it is effectively implemented and maintained. It contains the three-year audit programme, the year-1 audit plan and an excerpt of the audit checklist.

# Scope

The procedure applies to all AIMS processes P01–P14 (AIMS-00-01 AIMS Manual), all applicable Annex A and CBS-specific controls (AIMS-03-03 Statement of Applicability) and all AI systems in the inventory. It covers internal audits only; external certification audits and supervisory inspections are coordinated by the AIMS Manager.

# References

- ISO/IEC 42001:2023, clause 9.2.

- ISO 19011:2018 Guidelines for auditing management systems (principles, programme management, audit activities, auditor competence).

- ISO/IEC 42006:2025 (requirements for bodies certifying AIMS) – used as a benchmark for AI-specific auditor competence.

- Institute of Internal Auditors – Global Internal Audit Standards (applied by the Internal Audit function) [verify current CBS internal audit charter].

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Finding classes used in this procedure:

| Class | Definition |
|---|---|
| Major nonconformity | Absence or total breakdown of a required process or control, or a situation that raises significant doubt that the AIMS can achieve its intended results (e.g. an AI system in production without any impact assessment). |
| Minor nonconformity | A single lapse or partial fulfilment of a requirement that does not by itself undermine the AIMS. |
| Observation | A situation that is not yet a nonconformity but may become one if not addressed. |
| Opportunity for improvement (OFI) | A suggestion to improve efficiency or effectiveness; not mandatory. |

# Roles and responsibilities

| Role | Responsibility |
|---|---|
| Director-General (DG) | Approves the audit programme; receives audit reports; guarantees the independence of the Internal Audit function. |
| Internal Audit function | Owns this procedure and the programme; appoints lead auditors and audit teams; reports results. |
| Lead auditor | Plans and leads individual audits; ensures conformity with ISO 19011; signs the audit report. |
| Technical expert (internal or external) | Supports the audit team on ML, LLM or statistical methodology topics; has no audit decision role. |
| AIMS Manager | Provides programme input (risks, changes, previous results); coordinates auditees; monitors corrective actions. |
| Auditees (AI System Owners, process owners) | Make evidence and staff available; agree corrections and corrective actions. |
| AIGB | Receives audit summaries; escalates major nonconformities. |

# Procedure

## Audit programme

The Internal Audit function maintains a three-year audit programme, aligned with the certification cycle. Over three years every clause 4–10 requirement, every applicable Annex A control, every CBS-specific control and every AI system in Production is audited at least once. Areas with higher risk are audited more often. The frequency is determined by:

- the risk level of the AI systems and processes involved (risk register AIMS-03-02 AI Risk Register and Treatment Plan);

- results of previous audits, KPI trends (AIMS-10-01 AIMS Monitoring and KPI Framework) and incidents;

- changes to the AIMS, AI systems (e.g. AI-005 going live) or legislation;

- requirements of the certification body and the maturity of the process.

Where efficient, AIMS audits are combined with ISMS (BIO2/ISO/IEC 27001) or privacy audits, using an integrated checklist, while reporting AIMS findings separately. The programme is approved by the DG annually and reviewed after each management review.

## Audit criteria

Audit criteria are: ISO/IEC 42001:2023 clauses 4–10 and the controls in the SoA; CBS AIMS documents listed in AIMS-00-01 AIMS Manual; applicable legal requirements as mapped in AIMS-12-01 Regulatory Crosswalk (AI Act, GDPR/UAVG, CBS Act); and relevant CBS policies (information security, statistical quality, integrity). Each audit plan specifies the criteria that apply to that audit.

## Auditor competence and independence

Auditors are selected so that the audit team as a whole has the competences in table 1. Lead auditors hold a recognised ISO/IEC 42001 lead auditor qualification or equivalent experience [verify available CBS staff; external sourcing may be needed in year 1].

Table 1 – Audit team competence profile

| Competence area | Expected knowledge and skills |
|---|---|
| Audit principles and methods | ISO 19011 principles, sampling, interviewing, evidence evaluation, reporting. |
| Management systems | ISO/IEC 42001 clauses and Annex A; harmonised structure; integration with ISO/IEC 27001. |
| AI technology | ML life cycle, model validation, drift, LLM and RAG architectures, evaluation of generative AI. |
| Statistics | Statistical production process, quality frameworks, disclosure control (provided by an expert if not in the team). |
| Legal and ethical | AI Act roles and obligations, GDPR, fundamental rights and impact assessment. |

Independence rules: auditors do not audit their own work or work for which they were responsible in the previous 12 months; members of AI Development Teams, the AIMS Manager and the AI Risk and Ethics Officer do not act as auditors in the AIMS audit programme; the Internal Audit function reports functionally to the DG [verify reporting line and any audit committee]; external technical experts sign a declaration of independence and confidentiality.

## Planning an audit

- The lead auditor prepares an audit plan at least four weeks before the audit: objectives, scope, criteria, team, schedule, auditees, sampling approach.

- The AIMS Manager and auditees confirm availability; the plan is shared with the auditees.

- The audit team reviews documentation (procedures, risk register, impact assessments, previous findings) and prepares checklists from the master checklist (section 6.11).

- For technical audits the team agrees in advance which reperformance tests are needed (e.g. reproducing a validation metric on a test set).

## Conducting an audit

- Opening meeting: confirm scope, plan, confidentiality and reporting.

- Collect evidence through interviews, observation of activities, review of records and, where appropriate, reperformance. Evidence is sampled from different AI systems and time periods; samples are recorded.

- Handle confidential microdata only in CBS secure environments; auditors do not copy confidential data.

- Evaluate evidence against the criteria; classify findings (section 4); confirm facts with auditees.

- Closing meeting: present findings and conclusions; agree on deadlines for correction plans.

## Reporting

The lead auditor issues the audit report within 10 working days of the closing meeting. The report contains objectives, scope, criteria, team, dates, sample, findings with evidence references, conclusion on conformity and effectiveness, and good practices. Reports go to the auditees, the AIMS Manager, the AIGB and the DG. A summary of all audits is an input to management review (AIMS-10-03 Management Review Procedure).

## Follow-up

Auditees register findings in the corrective action log under AIMS-11-01 Nonconformity and Corrective Action Procedure. Deadlines: correction plan for a major nonconformity within 10 working days and implementation within 60 days; for a minor nonconformity a plan within 20 working days and implementation within 90 days. The lead auditor verifies the effectiveness of corrective actions for major nonconformities, normally by a follow-up audit; for minor nonconformities verification is done in the next scheduled audit or by document review. Observations and OFIs are recorded in AIMS-11-02 Continual Improvement Register.

## Monitoring and review of the programme

The Internal Audit function reports programme delivery quarterly (KPI-15 in AIMS-10-01 AIMS Monitoring and KPI Framework) and evaluates annually whether the programme met its objectives, whether auditor competence was adequate and whether risks and changes require a different focus.

## Three-year audit programme

Year 1 corresponds to 2027 (pre-certification year); years 2 and 3 coincide with the surveillance audits of the certification cycle. "●" = full audit; "○" = sample or follow-up. Dates to be aligned with AIMS-12-02 Implementation Roadmap.

Table 2 – Audit programme 2027–2029

| Audit area | Clauses / controls | Y1 2027 | Y2 2028 | Y3 2029 | Risk / rationale |
|---|---|---|---|---|---|
| Context, scope and interested parties | 4.1–4.4; A.2 | ● | ○ | ● | Medium – changes in AI Act |
| Leadership, policy and roles | 5.1–5.3; A.2.2–A.2.4; A.3.2 | ● | ○ | ● | Medium |
| Concern reporting | A.3.3 | ● |  | ● | Medium |
| Risk management and SoA | 6.1.1–6.1.3; 8.2; 8.3 | ● | ● | ● | High – core of AIMS |
| Impact assessment | 6.1.4; 8.4; A.5.2–A.5.5 | ● | ● | ● | High – fundamental rights, trust |
| Objectives and change planning | 6.2; 6.3 | ● | ○ | ● | Low |
| Resources | 7.1; A.4.2–A.4.6 | ○ | ● | ○ | Medium |
| Competence, awareness, communication | 7.2–7.4 | ● | ○ | ● | Medium – AI literacy |
| Documented information | 7.5 | ○ | ● | ○ | Low – shared with ISMS |
| Life cycle: AI-001 coding | 8.1; A.6.1.2–A.6.2.8; A.7 | ● |  | ● | High – production statistics |
| Life cycle: AI-002 editing / imputation | 8.1; A.6; A.7 | ○ | ● |  | High |
| Life cycle: AI-003 CPI classification | 8.1; A.6; A.7; A.10.3 | ● |  | ● | High – CPI is key indicator |
| Generative AI: AI-004 assistant | A.8.2; A.9.2–A.9.4; A.10.2–A.10.3 | ● | ● | ○ | High – confidentiality, supplier |
| Generative AI: AI-005 public assistant | A.6.2.4–A.6.2.6; A.8.2–A.8.5; A.9 | ○ (design) | ● | ● | High – public trust, Art. 50 |
| Experimental: AI-006 imagery | A.6.1.3; A.7.3; A.7.5 |  | ○ | ● | Low while experimental |
| Data for AI | A.7.2–A.7.6 | ● | ○ | ● | High – confidentiality, provenance |
| Transparency and incidents | A.8.2–A.8.5 | ● | ● | ○ | Medium |
| Suppliers and customers | A.10.2–A.10.4 | ● | ○ | ● | High – LLM supplier dependency |
| CBS-specific controls | CBS-C01–CBS-C07 | ● | ○ | ● | High – statistical integrity |
| Performance evaluation | 9.1; 9.3 | ● | ● | ● | Required each year |
| Improvement | 10.1; 10.2 | ● | ● | ● | Required each year |

## Year-1 audit plan (2027)

Table 3 – Year-1 audit plan by quarter

| Quarter | Audit | Scope | Team | Output |
|---|---|---|---|---|
| Q1 2027 | No audit – programme set-up | Approve programme; appoint or contract lead auditor; train internal auditors in ISO/IEC 42001 | Internal Audit function | Approved programme |
| Q2 2027 | Audit 1 – Documentation readiness review | Clauses 4–7 design; SoA; risk and impact methodology; document control (desk review and interviews) | Lead auditor + 1 | Readiness report; early findings |
| Q3 2027 | Audit 2 – Life cycle and data (AI-001, AI-003) | 8.1; A.6; A.7; CBS-C01–C04; monitoring of production systems; sample of change records | Lead auditor + ML expert + methodologist | Audit report |
| Q3 2027 | Audit 3 – Generative AI and suppliers (AI-004; AI-005 design) | A.8; A.9; A.10; CBS-C05; acceptable use; supplier contracts; Art. 50 disclosures | Lead auditor + CISO-nominated security auditor (not involved in design) | Audit report |
| Q4 2027 (Oct–Nov) | Audit 4 – Full-scope pre-certification audit | All clauses 4–10, sample of all Annex A objectives, AI-002, follow-up of audits 1–3; at least 3 months of operating evidence | Full team | Audit report; input to management review |
| Q4 2027 (Dec) | Follow-up | Verification of corrective actions for major findings before certification stage 1 | Lead auditor | Follow-up note |

## Audit checklist (excerpt)

The master checklist contains questions for all clauses and controls. The excerpt below shows the type of questions and the evidence expected.

Table 4 – Checklist excerpt

| No. | Reference | Question | Evidence expected | Result |
|---|---|---|---|---|
| 1 | 4.3; A.6.2.7 | Is every AI system in use at CBS, including pilots and generative AI tools, registered in the inventory with its CBS role? | Inventory AIMS-05-06; comparison with procurement and IT asset data |  |
| 2 | 5.1 | How has top management reviewed AIMS performance and allocated resources in the last 12 months? | Management review minutes; budget decision |  |
| 3 | 5.2; A.2.4 | Has the AI Policy been reviewed in the planned interval and after the Digital Omnibus changes to the AI Act? | Policy version history; review record |  |
| 4 | 6.1.2 | Are risks assessed on all five impact dimensions with the approved 5 × 5 scale, and are acceptance decisions taken at the right level? | Risk register; AIGB decisions for High risks |  |
| 5 | 6.1.3 | Does every control in the SoA trace to a risk treatment decision, and is every exclusion justified? | SoA; treatment plan |  |
| 6 | 6.1.4; A.5.4 | For a sampled system, does the impact assessment consider effects on groups of individuals (e.g. accuracy across subgroups) and is it approved? | Completed AIMS-03-05; AIGB approval |  |
| 7 | 7.2 | Can the AI System Owner and Development Team of a sampled system show that they meet their competence profile? | Training records; competence assessment |  |
| 8 | A.6.2.4; CBS-C03 | Was the current production model of AI-001 independently validated before release, and were acceptance criteria met? | Validation report signed by Head of Methodology |  |
| 9 | A.6.2.6 | How are drift alerts for AI-003 detected, escalated and resolved? Show the last three alerts. | Monitoring dashboard; alert log |  |
| 10 | A.6.2.8 | Can the coding decision for a sampled survey answer be traced to model version, input and time? | Event logs; model registry |  |
| 11 | A.7.5 | Is the provenance of the web-scraped data for AI-003 recorded, including source terms and collection date? | Data provenance records (AIMS-06-02) |  |
| 12 | A.9.2; CBS-C05 | How does CBS prevent confidential data being entered into AI-004? Test the technical and organisational measures. | Acceptable use policy; DLP configuration; awareness records |  |
| 13 | A.8.5; CBS-C06 | Are AI-004 and AI-005 users informed that they interact with AI, and is each production system in the Algorithm Register? | Screenshots; register entries |  |
| 14 | A.10.2; A.10.3 | Does the contract with the LLM supplier allocate responsibilities for model changes, incidents, data location and use of CBS data for training? | Contract; supplier assessment (AIMS-09-02) |  |
| 15 | 10.2 | For a sampled nonconformity, were root causes identified and the effectiveness of corrective action verified? | Corrective action log (AIMS-11-01) |  |

# Records

- Approved audit programme and annual updates.

- Audit plans, checklists with completed results, evidence references and sampling records.

- Audit reports and follow-up notes.

- Auditor competence and independence declarations.

- Retention: at least one certification cycle plus [x] years per CBS selection list [verify].

# Related documents

- AIMS-00-01 AIMS Manual

- AIMS-03-03 Statement of Applicability

- AIMS-10-01 AIMS Monitoring and KPI Framework

- AIMS-10-03 Management Review Procedure

- AIMS-11-01 Nonconformity and Corrective Action Procedure

- AIMS-11-02 Continual Improvement Register

- AIMS-12-01 Regulatory Crosswalk

- AIMS-12-02 Implementation Roadmap
