Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

AI Competence and Literacy Programme

| Document ID | AIMS-04-02 |
|---|---|
| Title | AI Competence and Literacy Programme |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clauses 7.2, 7.3; Annex A.4.6; EU AI Act Art. 4 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This programme makes sure that everyone at CBS who designs, uses, oversees, governs or audits AI has the knowledge and skills their role requires, and that all staff are aware of the AI Policy and what it means for their work. It implements the competence and awareness requirements of ISO/IEC 42001 and the AI literacy duty of the EU AI Act, and provides the evidence that both are met.

For CBS, AI competence is part of statistical professionalism. The European Statistics Code of Practice expects sound methodology and staff with the right skills; AI does not change that expectation, it adds to it. A coder who trusts a model suggestion without checking, or a colleague who pastes survey answers into a public chatbot, creates risks to accuracy and statistical confidentiality that no technical control fully removes.

# 2  Scope

The programme applies to all CBS staff at all locations (The Hague, Heerlen, Bonaire), including temporary staff, trainees, external hires and contractors who work with CBS AI systems or data. Suppliers that develop or operate AI on behalf of CBS must demonstrate equivalent competence through contract requirements in AIMS-09-01 AI Supplier and Customer Management Procedure. It covers all six AI systems in the portfolio (AI-001 to AI-006) and any AI tool approved under AIMS-08-01 AI Acceptable Use Policy.

# 3  References

| Reference | Relevance |
|---|---|
| ISO/IEC 42001:2023 clause 7.2 | Determine competence, ensure it through education, training or experience, take action to close gaps, keep evidence |
| ISO/IEC 42001:2023 clause 7.3 | Awareness of the AI policy, contribution to AIMS effectiveness and consequences of not conforming |
| Annex A.4.6 Human resources | Document the competences needed for each AI system |
| EU AI Act Art. 4 (as amended by Regulation (EU) 2026/1744) | Providers and deployers take measures to support the development of AI literacy of staff and others who operate or use AI on their behalf. Applies since 2 February 2025; amended wording applies since 27 July 2026. The amended text does not require a guaranteed level per individual [verify national enforcement arrangements]. |
| European Statistics Code of Practice | Professional competence and sound methodology |
| ISO 19011 | Competence of auditors |
| Algorithm Framework (Algoritmekader) | Government guidance on knowledge and skills for responsible algorithm use |

Although the amended Art. 4 asks only for measures that support AI literacy, CBS chooses to keep a role-based programme with mandatory tiers and evidence, because ISO/IEC 42001 clause 7.2 requires competence to be ensured and evidenced, and because CBS handles confidential microdata.

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. In this document AI literacy means the skills, knowledge and understanding that allow a person to use or deal with AI in an informed way, aware of its opportunities, limitations and risks. Competence means the demonstrated ability to apply knowledge and skills in a specific AIMS role.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AIMS Manager | Owns the programme; maintains the competence matrix and training content in cooperation with subject owners; reports completion and effectiveness to management review. |
| [HR / Learning and Development – confirm unit] | Hosts modules in the learning management system (LMS), records completion, links mandatory tiers to onboarding and role changes. |
| Line managers | Make sure their staff complete the tiers that apply to them before they get access to AI tools or AIMS roles; discuss competence in the annual performance cycle. |
| AI System Owner | Defines system-specific competence (for example how to interpret confidence scores in AI-001); confirms that operators and overseers of their system are trained. |
| AI Risk and Ethics Officer | Provides content on risk, impact assessment, ethics and fundamental rights; delivers Tier 3 and 4 sessions. |
| DPO, CISO | Provide privacy and security content; confirm that acceptable use content is correct. |
| Head of Methodology | Defines competence for developers and methodologists (Tier 2) and for validation. |
| Internal Audit function | Ensures auditors meet Tier 5 requirements. |
| AIGB | Approves the programme; completes Tier 4 itself. |

# 6  Programme

## 6.1  Competence matrix per AIMS role

The matrix defines the minimum competence for each fixed AIMS role. Competence is gained through education, training or experience and is evidenced as shown. Gaps found at appointment or in the annual evaluation are closed within [six months].

| Role | Required knowledge | Skills | How gained | How evidenced |
|---|---|---|---|---|
| Director-General (DG) and CBS Management Board | AI Policy; EU AI Act basics and CBS obligations; AI risk appetite; strategic value and limits of AI for official statistics | Set direction; weigh AI risks against statistical objectives; challenge proposals | Tier 4 briefing; AIGB reports | LMS record; attendance list |
| AI Governance Board (AIGB) | As above plus risk methodology, impact assessment, SoA, AI Act classification | Approve or reject high risks and impact assessments with documented reasoning | Tier 4 workshop; induction pack | LMS record; AIGB minutes |
| AIMS Manager | ISO/IEC 42001 in depth; management system practice; related CBS frameworks (BIO2, privacy, quality) | Run the management system; coordinate audits and reviews; document control | ISO/IEC 42001 Lead Implementer course or equivalent; experience | Certificate; CV |
| AI System Owner | Intended purpose, limits and risks of own system; risk acceptance rules; oversight duties; transparency duties | Make accountable decisions on risk; manage incidents; communicate about the system | Tier 3; system handover | LMS record; signed RDR and risk acceptance |
| AI Development Team | ML methods relevant to the system; data protection by design; secure development; testing and validation; documentation duties | Build, test, document and monitor AI systems according to AIMS-05-01 | Education; Tier 2; peer review | Degree or equivalent; LMS record; code review history |
| AI Risk and Ethics Officer | ISO/IEC 23894, 42005, IAMA; fundamental rights; AI Act | Facilitate risk and impact assessments; challenge first line | Specialist training; experience | Certificates; CV |
| DPO / CISO | AI-specific privacy and security risks (model inversion, prompt injection, data leakage) | Advise on AI systems; assess incidents | Specialist courses; Tier 3 | Certificates; LMS record |
| Head of Methodology | Statistical validity of ML output; bias and drift; validation methods | Independent validation; set thresholds | Experience; Tier 2 | Validation reports |
| Internal Audit function | ISO 19011; ISO/IEC 42001; AI lifecycle basics | Plan and perform AIMS audits; assess AI evidence | Tier 5; auditor training | Certificate; audit file review |
| Procurement | AI procurement requirements; supplier role under AI Act | Apply AIMS-09-02 in tenders and contracts | Procurement module (Tier 3 extract) | LMS record |
| Communications | Transparency duties (AI Act Art. 50, Algorithm Register); incident communication | Write plain-language AI information; manage AI-005 messaging | Transparency module | LMS record |
| Human overseers (coders, analysts, AI-005 answer reviewers) | System limits; automation bias; override and stop routes | Judge AI output critically; escalate | Tier 1 + oversight module (AIMS-08-02) | LMS record; calibration results |
| All staff | AI Policy; acceptable use; how to report concerns | Recognise AI risks in daily work | Tier 0 | LMS record; signed acknowledgement |

## 6.2  Training tiers

Training is organised in six tiers. A person completes every tier that applies to their roles; higher tiers do not replace Tier 0.

| Tier | Audience | Core content | Format and duration | Frequency and status |
|---|---|---|---|---|
| T0 Awareness | All staff, including Bonaire and contractors | What AI is and is not; AI at CBS (AI-001 to AI-006); AI Policy and principles; acceptable use; confidentiality; how to report concerns | E-learning, [45 min], Dutch and English, with short test | At onboarding and annually; mandatory |
| T1 AI users | Users of AI-004; staff who work with output of AI-001 to AI-003 and AI-005 | Strengths and limits of the system used; prompt practice; verifying output; disclosure; incident reporting; automation bias | E-learning plus [2 h] practical session per system | Before access is granted; refresh every [2 years] or on major change; mandatory |
| T2 Developers and methodologists | AI Development Team; methodologists; data engineers | Lifecycle procedure; data management; bias and fairness testing; validation; documentation; secure ML; LLM risks (prompt injection, hallucination) | Classroom/online course [2 days] plus on-the-job coaching | Within 3 months of starting; annual update session; mandatory |
| T3 AI System Owners | AI System Owners and deputies; DPO, CISO, Procurement and Communications specialists (relevant modules) | Accountability; risk acceptance; impact assessment; transparency and Algorithm Register; incident handling; supplier management | Workshop [half day] with case studies from the CBS portfolio | On appointment; refresh every [2 years]; mandatory |
| T4 Management and AIGB | DG, Management Board, AIGB members | AI Act obligations and liabilities; risk appetite; reading AIMS reports; strategic AI questions for official statistics | Briefing [2 h] plus annual update in an AIGB meeting | On appointment and annually; mandatory |
| T5 Internal auditors | Internal Audit function and guest auditors | ISO/IEC 42001 audit criteria; auditing AI evidence (model cards, validation, logs); sampling | External course or internal module [1–2 days] | Before first AIMS audit; refresh as standard changes; mandatory |

## 6.3  System-specific modules

Tier 1 and Tier 2 include a module for each AI system that a person works with. The AI System Owner owns the content and updates it when the system changes significantly (for example a new model version or a new confidence threshold).

| System | Audience | Specific learning outcomes |
|---|---|---|
| AI-001 | Expert coders; survey statisticians | Explain how the classifier assigns ISCO and NACE codes and what the confidence score means; recognise typical error patterns (ambiguous job titles, multiple activities, new occupations); apply the manual coding rules to cases below the threshold; code the blind quality sample without seeing the model suggestion. |
| AI-002 | Statistical analysts | Understand which variables are imputed by the model and how imputed values are flagged; judge plausibility at record and aggregate level; know when to override and how to document it; explain the effect of imputation on variance. |
| AI-003 | Price analysts | Interpret classification of scraped products into CPI product groups; check low-confidence and new products; recognise drift caused by retailer website changes; follow the fallback when scraping fails. |
| AI-004 | All pilot users | Know what data may and may not be entered; write effective prompts; verify facts, figures and code; recognise hallucinated references; disclose AI use; report problems through the gateway feedback button. |
| AI-005 | Answer reviewers; Communications; information service staff | Judge whether an answer matches published CBS figures and metadata; recognise unsafe, misleading or out-of-scope answers; use the escalation and stop routes; handle feedback from the public. |
| AI-006 | Researchers | Understand limits of image classification for land-use; document experiments; observe licence and data rules; know that experimental output may not be published as official statistics. |

## 6.4  Delivery and accessibility

- All e-learning is available in Dutch and English and works for staff in Bonaire, with live sessions offered at times that suit the Caribbean time zone at least once per cycle.

- Material meets the government accessibility standard for digital content [verify current requirement] and uses plain language.

- Practical sessions use anonymised or synthetic examples; confidential microdata is never used in training material.

- Short refreshers (“AI tips of the month”) are published on the intranet through the channels in AIMS-04-03 AIMS Communication Plan.

## 6.5  Programme roadmap (first year)

| Period | Milestone |
|---|---|
| Q1 2027 | Tier 0 e-learning live; Tier 4 briefing for Management Board and AIGB; competence assessment of all current AIMS role holders. |
| Q2 2027 | Tier 1 modules for AI-001 to AI-004; Tier 3 workshop for all AI System Owners; link Tier 1 completion to AI-004 access. |
| Q3 2027 | Tier 2 course for AI Development Team and methodologists; Tier 5 training before the first internal AIMS audit. |
| Q4 2027 | AI-005 reviewer module before go-live [subject to AI-005 timeline]; first annual evaluation reported to management review. |

## 6.6  Awareness content (clause 7.3)

Tier 0 and the communication activities in AIMS-04-03 AIMS Communication Plan ensure that every staff member understands the following messages.

| Topic | Key message for staff | Source document |
|---|---|---|
| AI Policy | CBS uses AI only where it supports reliable, independent and confidential official statistics, and remains accountable for every result. | AIMS-02-01 AI Policy |
| Responsible AI principles | Human responsibility, transparency, fairness, confidentiality, robustness and sustainability guide every AI system. | AIMS-02-03 Responsible AI Principles |
| Acceptable use | Use approved tools only; never put confidential microdata or personal data into non-approved tools; check output; say when you used AI. | AIMS-08-01 AI Acceptable Use Policy |
| Concern reporting | Anyone can raise a concern about an AI system, openly or confidentially, without fear of reprisal. | AIMS-02-04 AI Concern Reporting Procedure |
| Your contribution | Accurate labels, careful oversight and prompt reporting of errors make the AI systems better and safer. | AIMS-08-02 Human Oversight Procedure |
| Consequences of not conforming | Breaches can harm respondents and public trust and may lead to withdrawal of access or disciplinary measures. | AIMS-08-01 AI Acceptable Use Policy |

## 6.7  Onboarding, role changes and leavers

- Tier 0 is part of the onboarding checklist for every new staff member and contractor; access to AI-004 is only granted after Tier 1 is recorded in the LMS (automated check in the LLM gateway access request where possible).

- When a person is appointed to an AIMS role (for example AI System Owner), the line manager and AIMS Manager compare the person’s competence with the matrix and agree a development plan for any gap.

- When a key person leaves, the AI System Owner checks the Resource Documentation Record (AIMS-04-01 AI Resources Documentation) for single points of dependency and arranges knowledge transfer.

## 6.8  Records of competence

Evidence of competence is kept so that it can be shown to auditors and, if requested, to supervisory authorities. Records include LMS completion and test results, certificates, CVs for specialist roles, competence assessments on appointment, development plans and calibration results for human overseers. Records are retained in line with AIMS-04-04 Control of Documented Information.

## 6.9  Annual evaluation of effectiveness

Each year the AIMS Manager evaluates whether the programme works, not just whether people attended. The evaluation uses the indicators below, feedback from participants and line managers, incident and nonconformity data (for example incidents where lack of knowledge was a root cause, AIMS-11-01 Nonconformity and Corrective Action Procedure) and changes in the AI portfolio or legislation. Results and proposed changes are reported to management review (AIMS-10-03 Management Review Procedure) and indicators feed AIMS-10-01 AIMS Monitoring and KPI Framework.

| Indicator | Target | Source |
|---|---|---|
| Tier 0 completion (all staff, rolling 12 months) | ≥ 95 % | LMS |
| AI-004 users with Tier 1 recorded before access | 100 % | LMS and gateway access list |
| AIMS role holders meeting matrix requirements | 100 % or plan in place | Competence assessments |
| Tier 0 test first-time pass rate | ≥ 80 % | LMS |
| Incidents and nonconformities with competence as root cause | Decreasing trend | AIMS-11-01 records |
| Overseer calibration agreement (AI-001 sample) | ≥ [90 %] | AIMS-08-02 monitoring |
| Participant rating of usefulness | ≥ 4 out of 5 | Course evaluation |

## 6.10  Closing competence gaps

Where the evaluation shows a gap, actions may include additional training, mentoring by an experienced colleague, temporary restriction of access to an AI tool, recruitment or external expertise. Gaps that affect an AI system’s risk level are recorded in AIMS-03-02 AI Risk Register and Treatment Plan. Structural improvements to the programme are entered in AIMS-11-02 Continual Improvement Register.

# 7  Records

| Record | Owner | Retention |
|---|---|---|
| LMS completion and test results per person | HR / L&D | Duration of employment + [2 years] |
| Certificates, CVs and competence assessments for AIMS roles | Line manager / AIMS Manager | Duration of role + [2 years] |
| Signed acknowledgements of the AI Acceptable Use Policy | HR / L&D | Duration of employment + [2 years] |
| Annual programme evaluation report | AIMS Manager | [7 years] |
| Training materials (versions) | AIMS Manager | [7 years] after withdrawal |

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-02-01 | AI Policy | Policy content for awareness |
| AIMS-02-02 | AI Governance Roles and Responsibilities | Fixed roles used in the matrix |
| AIMS-04-01 | AI Resources Documentation | Human resources per AI system |
| AIMS-04-03 | AIMS Communication Plan | Awareness communication channels |
| AIMS-08-01 | AI Acceptable Use Policy | Acceptable use rules and acknowledgement |
| AIMS-08-02 | Human Oversight Procedure | Oversight competence |
| AIMS-10-01 | AIMS Monitoring and KPI Framework | Programme indicators |
