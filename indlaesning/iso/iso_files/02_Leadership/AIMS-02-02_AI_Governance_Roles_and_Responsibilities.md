Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

# AIMS-02-02 AI Governance Roles and Responsibilities

| Document ID | AIMS-02-02 |
|---|---|
| Title | AI Governance Roles and Responsibilities |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | Director-General (DG) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Clause 5.1 (leadership and commitment), 5.3 (roles, responsibilities and authorities); Annex A control A.3.2 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft prepared for review by the AI Governance Board (AIGB). Model document – placeholders in [square brackets] to be resolved. |

# 1 Purpose

This document defines how AI is governed at CBS: the governance structure, the terms of reference of the AI Governance Board (AIGB), the responsibilities and authorities of each AIMS role, a RACI matrix for the main AIMS processes, and how top management demonstrates leadership. It implements clauses 5.1 and 5.3 and Annex A control A.3.2 of ISO/IEC 42001:2023.

# 2 Scope

It applies to all roles that take part in the AIMS within the scope of AIMS-01-03 AIMS Scope Statement, for all AI systems AI-001 to AI-006 and future systems in AIMS-05-06 AI System Inventory.

# 3 References

- ISO/IEC 42001:2023 clauses 5.1 and 5.3; control A.3.2 (AI roles and responsibilities); control A.10.2 (allocating responsibilities with third parties) for the interface with AIMS-09-01.

- Institute of Internal Auditors, Three Lines Model (2020).

- GDPR Articles 37–39 (position and tasks of the DPO).

# 4 Terms

Terms are defined in AIMS-00-02 Terms, Definitions and Abbreviations. In this document "the line" means the first line (owning and operating AI), "the second line" means specialist oversight and challenge functions, and "the third line" means independent assurance.

# 5 Roles and responsibilities

The roles are the subject of this document and are described in section 6. The AIMS Manager maintains this document; the Director-General (DG) approves it. Appointments to named roles are recorded in the AIMS role register kept by the AIMS Manager.

# 6 AI governance

## 6.1 Governance structure

CBS applies the three lines model to AI, integrated with its existing governance for information security, privacy and statistical quality. Ultimate accountability lies with the Director-General (DG), who exercises it together with the CBS Management Board. The Management Board delegates oversight of AI to the AI Governance Board (AIGB), chaired by one of its members. The figure and table below show the structure.

Figure 1 – CBS AI governance structure (three lines model)

| Line | Roles | Main contribution |
|---|---|---|
| Top management | Director-General (DG); CBS Management Board | Sets direction (AI Policy, objectives, risk appetite), provides resources, is accountable externally to the CCS, the Minister and the public. |
| Governance body | AI Governance Board (AIGB) | Oversees AI on behalf of the Management Board; takes the decisions reserved to it (section 6.2). |
| First line | AI System Owner; AI Development Team; Procurement; Communications; line managers and staff using AI | Own and manage AI risks in daily work; build, buy, operate and use AI systems in line with AIMS procedures. |
| Second line | AIMS Manager; AI Risk and Ethics Officer; DPO / FG; CISO; Head of Methodology | Set methods and standards, advise, challenge and monitor the first line; independent validation of statistical validity (Head of Methodology). |
| Third line | Internal Audit function | Independent and objective assurance on the AIMS to the DG and the AIGB. |
| External oversight | CCS; Dutch Data Protection Authority (AP); Netherlands Court of Audit; Eurostat/ESS peer review; certification body | External supervision, audit and assurance. |

## 6.2 Terms of reference of the AI Governance Board (AIGB)

### 6.2.1 Purpose and mandate

The AIGB oversees the development, provision and use of AI at CBS on behalf of the CBS Management Board. It ensures that AI is used in line with the AI Policy AIMS-02-01 AI Policy, the Responsible AI Principles AIMS-02-03 Responsible AI Principles and the risk acceptance rules in AIMS-03-01 AI Risk Management Methodology. It has the decision rights listed in section 6.2.4 and may escalate any matter to the Management Board.

### 6.2.2 Membership

| Member | Status | Notes |
|---|---|---|
| Member of the CBS Management Board [designated by the DG – confirm portfolio] | Chair, voting | Accountable to the Management Board for the AIGB's work. |
| Head of Methodology | Voting | Statistical validity; independent validation. |
| AI Risk and Ethics Officer | Voting | Owner of risk and impact methodology; presents second-line opinion on each decision. |
| CISO | Voting | Information security; link to the ISMS. |
| [Head of IT / CIO – confirm role name] | Voting | Platforms, operations, AI Development Team management. |
| Two directors of statistical divisions that own production AI systems [confirm] | Voting, two-year rotating term | Business perspective; represent AI System Owners. |
| Data Protection Officer (DPO / FG) | Advisory, non-voting | Non-voting to protect the DPO's independent position under the GDPR; advice is minuted. |
| AIMS Manager | Secretary, non-voting | Prepares agenda, papers and minutes; tracks actions. |
| Internal Audit function | Standing observer, non-voting | Attends to stay informed; takes no management decisions to keep its independence. |
| AI System Owners, Procurement, Communications, Legal Affairs [confirm], Works Council observer by invitation | Invited per item | Present and answer questions on their items. |

The DG appoints the chair and a deputy chair from among the voting members. The membership is reviewed annually.

### 6.2.3 Meetings, quorum and decision-making

- Frequency: at least quarterly. An extra meeting is held within five working days when needed for an S1 or S2 incident, an urgent release decision or a supervisory request.

- Quorum: the chair or deputy chair plus at least half of the voting members, including the Head of Methodology or the AI Risk and Ethics Officer.

- Decisions: by consensus where possible; otherwise by simple majority of voting members present, with the chair having a casting vote.

- Written procedure: urgent decisions may be taken by e-mail if no voting member objects within two working days; they are confirmed in the next meeting's minutes.

- Conflicts of interest: a member who is the AI System Owner or sponsor of a system does not vote on acceptance of that system's risks or impact assessment.

- Dissent: a negative opinion of the AI Risk and Ethics Officer or negative advice of the DPO is minuted. If the AIGB decides against it, the reasons are recorded and the DG is informed within five working days.

- Minutes: circulated within ten working days and retained under AIMS-04-04.

### 6.2.4 Decision rights

The AIGB decides on:

- approval of AI system impact assessments (AIMS-03-04) and of the EU AI Act classification and CBS role determination for each AI system;

- acceptance of AI risks scored High (10–16); Critical risks (20–25) cannot be accepted and must be treated;

- approval of the Statement of Applicability (AIMS-03-03) and its updates;

- approval of release to production of an AI system with any residual High risk, and of any new public-facing AI system (such as AI-005);

- suspension or withdrawal of an AI system (the DG and the AI System Owner can also suspend a system immediately in an emergency);

- exceptions to the AI Policy, the Responsible AI Principles or AIMS-08-01, for a limited time and with conditions;

- approval of AIMS-01-01, AIMS-01-02, AIMS-02-03 and AIMS-02-04, and scope boundary cases under AIMS-01-03;

- proposals to the Management Board on AI objectives (AIMS-03-06), the AI Policy and AIMS resources.

### 6.2.5 Reporting

The chair reports quarterly to the CBS Management Board on AI risks, incidents, impact assessments and AIMS performance. Through the DG, CBS reports annually to the CCS on its AI use and significant AI-related methodological changes. The AIGB provides input to management review under AIMS-10-03.

## 6.3 Responsibilities and authorities

| Role | Responsibilities | Authorities |
|---|---|---|
| Director-General (DG) | Ultimately accountable for the AIMS and its results Signs the AI Policy Chairs management review Accountable to the CCS, the Minister and the public for AI use | Approves the AI Policy and this document Appoints the AIGB chair, AIMS Manager and AI Risk and Ethics Officer Can suspend any AI system |
| CBS Management Board | Sets AI strategy, objectives and risk appetite Provides resources Integrates AIMS requirements in CBS planning and control | Approves AI objectives, the scope statement and AIMS budget |
| AI Governance Board (AIGB) | Oversees AI on behalf of the Management Board (section 6.2) | Decision rights in section 6.2.4 |
| AIMS Manager | Ensures the AIMS conforms to ISO/IEC 42001 and reports on its performance to top management (through the AIGB and management review) Runs the AIMS day to day; maintains AIMS documents and the AI System Inventory with System Owners Coordinates context review, SoA, KPIs, internal audit follow-up and management review Secretary of the AIGB; first contact for AI concerns | Can require any unit to provide AIMS information Can stop a release that lacks required AIMS records, pending AIGB decision |
| AI System Owner | Business owner of one AI system; accountable for its risks, impact assessment, intended use, human oversight and performance over the life cycle Ensures staff using the system are competent Reports incidents and changes | Accepts Low risks; accepts Medium risks together with the AI Risk and Ethics Officer Approves release (if no residual High risk) and can suspend the system |
| AI Development Team | Designs, builds, tests, deploys and maintains AI systems according to AIMS-05-01 Produces technical documentation, logs and monitoring Handles technical incident response | Can roll back a model version in an incident Cannot validate its own models for production (independent validation by the Head of Methodology) |
| AI Risk and Ethics Officer | Owns the AI risk and impact assessment methodology (AIMS-03-01, AIMS-03-04) Reviews and challenges every assessment; gives a second-line opinion to the AIGB Advises on ethics, fairness and fundamental rights | Co-approves Medium risks Can escalate any AI matter directly to the AIGB chair or the DG |
| Data Protection Officer (DPO / FG) | Independent advice and monitoring of GDPR/UAVG compliance for AI Advises on every DPIA embedded in an impact assessment Contact point for the AP | Direct access to the DG; cannot be instructed on the content of advice Can raise a matter with the AP as foreseen in the GDPR |
| Chief Information Security Officer (CISO) | Ensures AI systems meet the ISMS and BIO2 Assesses AI-specific security threats; leads security incident response | Can block release of an AI system with unacceptable security risk, pending AIGB decision |
| Head of Methodology | Responsible for statistical validity of AI-based methods Organises independent validation (AIMS-05-03) and approves methods for production use | Can refuse to approve a method for official statistics Can require re-validation after drift or change |
| Internal Audit function | Plans and performs AIMS internal audits (AIMS-10-02) Reports findings to the DG and the AIGB | Unrestricted access to records, systems and staff for audit purposes |
| Procurement | Applies AI procurement requirements (AIMS-09-02) in tenders and contracts Manages supplier contracts with the System Owner | Can refuse to contract a supplier that does not meet mandatory requirements, pending AIGB decision |
| Communications | Publishes information on CBS AI use (AIMS-07-01); manages external communication on AI incidents (AIMS-07-02) Supports the AIMS communication plan (AIMS-04-03) | Approves public wording on AI use |
| All line managers and staff | Follow the AI Policy and AIMS-08-01; complete required training; report concerns and incidents | Can raise concerns through any channel in AIMS-02-04 without retaliation |

Each role holder has a named deputy recorded in the AIMS role register. The AI System Owner for each system is recorded in AIMS-05-06. Responsibilities for AI suppliers and customers are allocated in contracts under AIMS-09-01.

## 6.4 RACI matrix for the main AIMS processes

R = Responsible (does the work), A = Accountable (one per process, approves), C = Consulted, I = Informed. Abbreviations: DG/MB = Director-General and CBS Management Board; AIMS M = AIMS Manager; ASO = AI System Owner; DEV = AI Development Team; R&E = AI Risk and Ethics Officer; HoM = Head of Methodology; IA = Internal Audit function; PROC = Procurement; COMM = Communications.

| Process | DG/ MB | AIGB | AIMS M | ASO | DEV | R&E | DPO | CISO | HoM | IA | PROC | COMM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AI Policy establishment and review | A | C | R | I | I | C | C | C | C | I | I | C |
| Context, interested parties, scope | A | C | R | C | I | C | C | C | C | I | I | C |
| AI risk assessment (per system) | I | I | I | A | R | C | C | C | C |  | I |  |
| Risk acceptance – Low / Medium |  | I | I | A | I | C* |  |  |  |  |  |  |
| Risk acceptance – High | I | A | I | R | I | C | C | C | C |  |  |  |
| AI system impact assessment | I | A | I | R | C | C | C | C | C |  |  | I |
| Statement of Applicability | I | A | R | I | I | C | C | C | C | I | I |  |
| Verification and validation |  | I | I | A | R | C |  | C | R |  |  |  |
| Release to production |  | C | I | A | R | C | C | C | C |  |  | I |
| AI incident handling | I | I | C | A | R | C | R | R | C |  | I | C |
| Supplier selection and contracting |  | I | C | A | C | C | C | C |  |  | R |  |
| AI concern handling | I | I | A | C | I | R | C | C | C | I |  |  |
| Internal audit of the AIMS | A | I | C | C | C | C | C | C | C | R | C | C |
| Management review | A | C | R | I | I | C | C | C | C | C | I | I |
| AI objectives | A | R | R | C | C | C | C | C | C | I | I | I |
| AI System Inventory and Algorithm Register |  | I | A | R | C | C | C |  |  |  |  | C |
| Nonconformity and corrective action | I | I | A | R | R | C | C | C | C | I | C |  |

* For Medium risks the AI Risk and Ethics Officer must co-sign the acceptance decision. Detailed steps for each process are in the referenced procedures; the matrix takes precedence over them if there is a conflict about accountability, and the AIMS Manager resolves any conflict at the next document review.

## 6.5 Leadership and commitment of top management (5.1)

Clause 5.1 asks top management to show leadership of the AIMS. The table shows how the DG and the CBS Management Board do this and what evidence is available to auditors.

| Leadership expectation (paraphrased) | How CBS top management demonstrates it | Evidence |
|---|---|---|
| AI policy and objectives fit the strategic direction of CBS | AI Policy signed by the DG; AI objectives adopted in the annual plan; AI part of the CBS strategy [confirm strategy document] | AIMS-02-01; AIMS-03-06; annual plan |
| AIMS requirements are part of business processes | Impact assessment and release gates built into the project and change process; AI in planning and control cycle | AIMS-05-01; project gate records |
| Resources are available | Budget and FTE for AIMS Manager, AI Risk and Ethics Officer, validation capacity and tooling decided annually | Management Board decisions; AIMS-04-01 |
| Importance of effective AI management is communicated | DG message at policy launch; AI topic in staff meetings; Management Board sponsor for AI literacy | AIMS-04-03; intranet items |
| The AIMS achieves its intended results | Quarterly AIGB report to the Management Board; KPI dashboard | AIMS-10-01; Management Board minutes |
| People are directed and supported to contribute | Roles appointed and recorded; deputies named; competence programme | AIMS role register; AIMS-04-02 |
| Continual improvement is promoted | Management review chaired by the DG; improvement register reviewed | AIMS-10-03; AIMS-11-02 |
| Other managers are supported in their roles | AIGB includes business directors; AI System Owners get support from second line | AIGB membership; advice records |

## 6.6 Interfaces with existing governance bodies

The AIGB does not replace existing CBS governance bodies. To avoid duplication, the following arrangements apply:

| Body or process | Relationship with the AIGB |
|---|---|
| Information security and privacy governance [confirm name of existing security/privacy board] | The CISO and DPO bring AI-related security and privacy risks to the AIGB; non-AI matters stay in the existing body. Joint items are decided once, in the AIGB, and minuted in both. |
| Methodology and quality governance [confirm name, e.g. methods council] | Approves statistical methods, including AI-based methods, on the advice of the Head of Methodology. The AIGB relies on that approval and does not re-assess statistical validity. |
| Project portfolio and IT change governance | AIMS gates (AIMS-05-01) are part of project and change approval. A project with an AI component cannot pass the production gate without the AIMS records. |
| Works Council (OR) | Consulted by the DG on AI that affects working methods or staff; the AIGB prepares the information. |
| Central Commission for Statistics (CCS) | Receives the annual AI report via the DG; may ask the AIGB chair to explain AI-related matters. |

## 6.7 Escalation paths

| Situation | Escalate from | Escalate to | Timing |
|---|---|---|---|
| Risk assessed as High | AI System Owner | AIGB (decision) | Next AIGB meeting, or written procedure if release depends on it |
| Risk assessed as Critical | AI System Owner or AI Risk and Ethics Officer | AIGB chair and DG | Within two working days; system not released or suspended |
| S1 or S2 AI incident | AI System Owner | AIGB chair, DG, Communications; DPO/CISO where relevant | Immediately, per AIMS-05-05 |
| Disagreement between first and second line | AI Risk and Ethics Officer, Head of Methodology, CISO or DPO | AIGB | Next meeting; earlier if a release is blocked |
| Concern involving AIGB member | AIMS Manager | DG | Per AIMS-02-04 |
| Supervisory request or inquiry on AI | Receiving role | DPO (AP), AIMS Manager, AIGB chair | Same working day |

## 6.8 Independence and segregation of duties

- The AI Development Team does not perform the independent validation of its own models; this is organised by the Head of Methodology.

- An AI System Owner cannot accept a High risk for their own system; this is reserved to the AIGB, where the owner does not vote.

- The DPO is advisory and non-voting in the AIGB and reports directly to the DG.

- The Internal Audit function does not design or operate AIMS controls and is a non-voting observer in the AIGB.

- The AIMS Manager does not own any AI system.

## 6.9 Appointment and changes

The DG appoints the AIGB chair, AIMS Manager and AI Risk and Ethics Officer. The Management Board appoints AI System Owners on proposal of the responsible director. Role holders are recorded by role in the AIMS role register [to be created by the AIMS Manager]; this document contains no personal names. Changes in role holders are communicated through AIMS-04-03.

# 7 Records

- AIMS role register (appointments and deputies).

- AIGB agendas, papers, minutes, decisions and written procedures.

- Quarterly AIGB reports to the Management Board; annual report to the CCS.

- Records of dissenting opinions and DG notifications.

# 8 Related documents

AIMS-00-01 AIMS Manual; AIMS-01-03 AIMS Scope Statement; AIMS-02-01 AI Policy; AIMS-02-03 Responsible AI Principles; AIMS-02-04 AI Concern Reporting Procedure; AIMS-03-01 AI Risk Management Methodology; AIMS-03-03 Statement of Applicability; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-06 AI Objectives and Change Planning; AIMS-04-02 AI Competence and Literacy Programme; AIMS-04-03 AIMS Communication Plan; AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-06 AI System Inventory; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-10-02 Internal Audit Procedure and Programme; AIMS-10-03 Management Review Procedure.
