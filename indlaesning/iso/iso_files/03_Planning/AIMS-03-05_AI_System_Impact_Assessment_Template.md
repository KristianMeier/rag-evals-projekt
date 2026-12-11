Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI System Impact Assessment Template

AIMS-03-05

| Field | Value |
|---|---|
| Document ID | AIMS-03-05 |
| Title | AI System Impact Assessment Template |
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

# How to use this template

This template records the integrated AI impact assessment (IAIA) described in AIMS-03-04 AI System Impact Assessment Procedure. It combines the ISO/IEC 42001 AI system impact assessment with the DPIA, IAMA, FRIA and AI Act classification modules, so that one document is produced per AI system. Text in grey italics is guidance and is deleted when the template is completed. Ratings use the likelihood and impact scales of AIMS-03-01 AI Risk Management Methodology. Save the completed assessment as IAIA-[system ID]-v[x.y] in the AIMS repository. A short worked example for AI-001 is given in Annex A.

| Field | Entry |
|---|---|
| AI system ID and name |  |
| Assessment version and date |  |
| Trigger (new system, change, periodic review, incident, other) |  |
| AI System Owner (role/unit) |  |
| Assessment team (roles) |  |
| Modules included (tick) | ☐ DPIA   ☐ IAMA   ☐ FRIA   ☐ AI Act role/value chain   ☐ Art. 50 transparency   ☐ Environmental |
| Related risk IDs (AIMS-03-02) |  |

# Part A – Screening

Complete with the AI Development Team. A "Yes" in group 1 or 2 requires a full assessment (sections 1–11). Group 3 determines which modules apply. If all answers are "No", sign at the bottom and submit to the AI Risk and Ethics Officer; the screening is the record.

| # | Question | Answer | Explanation |
|---|---|---|---|
| 1.1 | Could the system involve a prohibited practice under AI Act Art. 5? | ☐ Yes   ☐ No |  |
| 1.2 | Could it be used in an Annex III area or as a safety component? | ☐ Yes   ☐ No |  |
| 1.3 | Are outputs used to take or prepare decisions about identifiable persons or businesses? | ☐ Yes   ☐ No |  |
| 2.1 | Are outputs used in published official statistics or public information? | ☐ Yes   ☐ No |  |
| 2.2 | Does it interact with the public or generate content they see? | ☐ Yes   ☐ No |  |
| 2.3 | Could errors or bias affect groups differently? | ☐ Yes   ☐ No |  |
| 2.4 | Is confidential microdata processed by or shared with a third party? | ☐ Yes   ☐ No |  |
| 2.5 | Does it replace or substantially change a statistical method or human task? | ☐ Yes   ☐ No |  |
| 3.1 | Are personal data processed? (→ DPIA module) | ☐ Yes   ☐ No |  |
| 3.2 | New algorithm with potential effect on citizens / Algorithm Register entry? (→ IAMA module) | ☐ Yes   ☐ No |  |
| 3.3 | Does CBS develop, substantially modify or brand the system? (→ AI Act role module) | ☐ Yes   ☐ No |  |
| 3.4 | Significant computing resources? (→ environmental module) | ☐ Yes   ☐ No |  |

| Screening outcome | Entry |
|---|---|
| ☐ No full IAIA needed   ☐ Full IAIA needed |  |
| AI System Owner – date |  |
| AI Risk and Ethics Officer review – date |  |

# 1  System description

Describe the system so that a reader without technical background understands what it does. For supplier systems use the supplier documentation (see AIMS-09-01 AI Supplier and Customer Management Procedure). Refer to design documentation in AIMS-05-02 AI Requirements and Design Template rather than copying it.

| Item | Description |
|---|---|
| Lifecycle stage (idea, development, pilot, production, retirement) |  |
| Technique and model (e.g. supervised classifier, gradient boosting, LLM via API, RAG) |  |
| Inputs and outputs |  |
| Level of automation (fully automatic, human-in-the-loop, advisory) |  |
| Statistical processes and publications affected |  |
| Infrastructure and location of processing |  |
| Suppliers and third-party components |  |
| CBS role (provider/developer, deployer, integrator) |  |

# 2  Intended purpose and reasonably foreseeable misuse

State the purpose in one or two sentences, the benefits expected, and the conditions of use. Then describe how the system could be used outside its purpose, by staff, users or third parties, intentionally or not (e.g. using an internal coding model to look up individuals, asking a public chatbot for predictions or political opinions). State the period and frequency of use (FRIA element b).

| Item | Description |
|---|---|
| Intended purpose |  |
| Expected benefits (and for whom) |  |
| Conditions and limits of use |  |
| Period and frequency of use |  |
| Reasonably foreseeable misuse |  |
| Measures already in place against misuse |  |

# 3  Affected parties

List all parties that may be affected directly or indirectly. Think of respondents and persons in registers, groups that may be under-represented, users of the statistics (policy makers, researchers, media, the public), CBS staff whose work changes, suppliers and society at large. Indicate whether they were consulted.

| Affected party or group | How affected (positive/negative) | Vulnerable or protected characteristics? | Consulted? How? |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

# 4  Data

Describe the data used for training, validation and operation. Refer to data documentation under AIMS-06-01 Data Management for AI Procedure and AIMS-06-02 Data Quality and Provenance Standard. For personal data, address necessity, proportionality and minimisation (DPIA).

| Item | Description |
|---|---|
| Data sources (survey, register, web, supplier) and provenance |  |
| Categories of personal data; special categories? |  |
| Confidential statistical data (CBS Act)? |  |
| Representativeness and known gaps or biases |  |
| Data minimisation and pseudonymisation measures |  |
| Retention of training data, logs and prompts |  |
| Transfers outside the EU/EEA? |  |

# 5  Legal basis and AI Act classification

Record the lawful basis for processing and the AI Act analysis following section 6.5 of AIMS-03-04. Explain each answer briefly. If the classification differs from the provisional classification in the AIMS, escalate to the AIGB.

| Question | Answer and justification |
|---|---|
| Lawful basis (GDPR Art. 6/9; CBS Act articles) |  |
| AI system under Art. 3(1)? |  |
| Prohibited practice (Art. 5)? |  |
| High-risk (Art. 6, Annex I/III; Art. 6(3) exception)? |  |
| Transparency obligations (Art. 50)? |  |
| CBS role; risk of becoming provider (Art. 25)? |  |
| General-purpose AI model used? Information obtained from provider? |  |
| Algorithm Register entry required? |  |

# 6  Impact analysis

For each category, describe potential impacts (positive and negative), rate likelihood (L) and severity (S) before mitigation on the 1–5 scales and calculate the score. Ratings of 5 or higher must be linked to a risk ID in AIMS-03-02. Add rows as needed; write "not applicable" with a reason where a category does not apply.

| Impact category | Description of potential impact | Affected party | L | S | Score | Risk ID |
|---|---|---|---|---|---|---|
| Non-discrimination and equal treatment (A.5.4) |  |  |  |  |  |  |
| Privacy and data protection (A.5.4; DPIA) |  |  |  |  |  |  |
| Statistical confidentiality and security |  |  |  |  |  |  |
| Other fundamental rights (IAMA part 4 / FRIA): dignity, expression, access to information, good administration |  |  |  |  |  |  |
| Staff and work (autonomy, de-skilling, workload) |  |  |  |  |  |  |
| Statistical quality and comparability (accuracy, bias, trend breaks) |  |  |  |  |  |  |
| Trust in official statistics and CBS independence (A.5.5) |  |  |  |  |  |  |
| Democratic processes and public debate (A.5.5) |  |  |  |  |  |  |
| Environmental impact (A.5.5) |  |  |  |  |  |  |
| Other societal or economic effects (A.5.5) |  |  |  |  |  |  |
| Benefits (describe; no rating) |  |  | – | – | – | – |

# 7  Mitigations

List the measures that reduce the impacts above. Indicate the Annex A control and CBS document where relevant, the owner and the due date. Technical measures (thresholds, testing, filters), organisational measures (procedures, training), contractual measures (supplier clauses) and communication measures all count.

| # | Mitigation | Impact(s) addressed | Annex A / CBS document | Owner | Due | Status |
|---|---|---|---|---|---|---|
| M1 |  |  |  |  |  |  |
| M2 |  |  |  |  |  |  |
| M3 |  |  |  |  |  |  |
| M4 |  |  |  |  |  |  |

# 8  Residual impact

Re-rate each impact assuming the mitigations are in place. Residual scores of 10 or higher require AIGB acceptance; 20 or higher are not acceptable.

| Impact category | Residual L | Residual S | Residual score | Rating | Acceptable? Justification |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

# 9  Human oversight

Describe how people oversee the system in line with AIMS-08-02 Human Oversight Procedure: who can intervene, at which point, with what information, and how automation bias is prevented. Include stop criteria (FRIA element e).

| Item | Description |
|---|---|
| Oversight model (in the loop, on the loop, in command) |  |
| Roles performing oversight and their competence |  |
| Information available to the overseer (confidence, explanations) |  |
| Ability to override, correct or stop |  |
| Measures against automation bias |  |
| Complaint and redress route for affected parties (FRIA element f) |  |

# 10  Transparency

Describe what information is given to which parties, following AIMS-07-01 AI Transparency Procedure: users of statistics (methodology notes, release notes on method changes), the public (Algorithm Register, AI disclosure under Art. 50), data subjects (privacy notice), staff and supervisors.

| Audience | Information provided | Channel | Responsible |
|---|---|---|---|
| Users of statistics |  |  |  |
| Members of the public / data subjects |  |  |  |
| Staff |  |  |  |
| Supervisory and oversight bodies (AP, CCS, Eurostat) |  |  |  |

# 11  Conclusion and sign-off

Summarise the overall conclusion and any conditions. The DPO gives advice on the DPIA module; the AIGB approves.

| Item | Entry |
|---|---|
| Overall conclusion | ☐ Proceed   ☐ Proceed with conditions   ☐ Do not proceed |
| Conditions |  |
| Confirmed AI Act classification |  |
| Next review date / trigger |  |

| Role | Decision / advice | Date | Signature |
|---|---|---|---|
| AI System Owner | Submitted |  |  |
| AI Risk and Ethics Officer | Reviewed |  |  |
| DPO (DPIA module) | Advice: |  |  |
| CISO | Reviewed |  |  |
| Head of Methodology | Reviewed |  |  |
| AIGB (chair) | ☐ Approved  ☐ With conditions  ☐ Rejected |  |  |

# Annex A – Worked example: AI-001 automated ISCO/NACE coding

Illustrative and abbreviated. Figures in [brackets] are placeholders; the real assessment must use measured values from V&V.

### Screening and description

| Item | Entry |
|---|---|
| Screening | Yes to 2.1 (outputs in published statistics), 2.3 (groups may be affected differently), 2.5 (replaces manual coding) and 3.1 (free-text answers may contain personal data). Full IAIA with DPIA module. IAMA module applied as good practice; FRIA not required. |
| System | Supervised text classifier that assigns ISCO-08 occupation codes and NACE economic activity codes to free-text answers in household and business surveys (e.g. Labour Force Survey). Production stage. Runs in CBS secure environment; no supplier model. |
| Automation | Answers with confidence above a threshold of [0.85] are coded automatically ([≈ 60] % of records); the rest go to professional coders, who also check a random [2] % sample of automatic codes. |
| Intended purpose | Consistent, faster and cheaper coding of occupation and activity for official statistics. Not used for any decision about respondents. |
| Foreseeable misuse | Reusing the model to infer occupation for individuals in other datasets; lowering the threshold to save costs without reassessment. |
| Affected parties | Respondents (indirectly, through representation in statistics); groups writing non-standard Dutch; users of labour market statistics; CBS coding staff. |
| Data | Historic manually coded answers ([n] records, [years]); free text can contain names of employers or persons (pseudonymised before training). No transfer outside CBS. |
| AI Act | AI system: yes. Prohibited: no. High-risk: no – statistical production is not an Annex III area and outputs are not used for decisions on persons. Art. 50: not applicable. CBS role: provider and deployer (in-house). Classification confirmed. |

### Impact analysis (extract)

| Impact | Description | L | S | Score | Mitigation | Residual |
|---|---|---|---|---|---|---|
| Non-discrimination | Lower accuracy for answers by respondents with limited Dutch or for new occupations leads to under-estimation of some groups in occupation statistics. | 3 | 4 | 12 High | M1 subgroup accuracy tests in V&V; segments below target routed to manual coding; annual bias report (R-007). | 2×3 = 6 Medium |
| Statistical quality | Classification revision (NACE Rev. 2.1) makes the model stale; systematic misclassification and trend break. | 4 | 4 | 16 High | M2 retraining with new codes; parallel run and bridging table; release note (R-008, R-010). | 2×4 = 8 Medium |
| Privacy and confidentiality | Model memorises names or employer details from free text. | 2 | 5 | 10 High | M3 pseudonymisation of training text; model not shared outside CBS; memorisation test (R-023). | 1×5 = 5 Medium |
| Staff and work | Coders’ tasks shift to difficult cases and quality checks; risk of automation bias in sample checks. | 3 | 3 | 9 Medium | M4 training; blind checks without showing model code; Works Council informed (R-025). | 2×3 = 6 Medium |
| Trust (societal) | Unexplained change in occupation statistics after introduction could reduce trust. | 2 | 4 | 8 Medium | Methodology note and Algorithm Register entry. | 1×4 = 4 Low |
| Environment | Small model, CPU training: negligible. | 1 | 1 | 1 Low | None needed. | 1 Low |
| Benefits | Faster releases, consistent coding, coders focus on complex cases. | – | – | – | – | – |

### Oversight, transparency and conclusion

- Human oversight: coders review all low-confidence records and a random sample of automatic codes; the AI System Owner can raise the threshold or stop automatic coding at any time; monthly quality dashboard (AIMS-05-05).

- Transparency: methodology note on the CBS website describing automatic coding; Algorithm Register entry; release notes when the model changes.

- Conclusion: proceed with conditions – M1 and M2 to be completed by Q2 year 1; residual impacts Medium, accepted by AI System Owner and AI Risk and Ethics Officer; AIGB approval of the IAIA. Next review: annually or at next classification change.
