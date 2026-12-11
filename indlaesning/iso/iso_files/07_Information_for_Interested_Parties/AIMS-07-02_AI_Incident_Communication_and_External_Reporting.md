Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

AI Incident Communication and External Reporting

| Document ID | AIMS-07-02 |
|---|---|
| Title | AI Incident Communication and External Reporting |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.8.3, A.8.4 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This procedure sets out how people outside the AI teams can report adverse effects of CBS AI systems, and who informs whom, when and how after an AI incident. Detection, classification and technical handling of incidents are covered by AIMS-05-05 AI Operation, Monitoring and Incident Procedure; this document starts where that procedure decides that communication or notification is needed.

# 2  Scope

All AI incidents involving AI-001 to AI-006, including incidents caused by suppliers. Personal data breaches and security incidents follow the CBS privacy and security incident processes; this procedure ensures the AI-specific communication is aligned with them, not duplicated.

# 3  References

- ISO/IEC 42001 Annex A.8.3 (external reporting) and A.8.4 (communication of incidents).

- GDPR Art. 33 and 34 – notification of personal data breaches to the Dutch Data Protection Authority (AP) within 72 hours, and to data subjects where the risk to them is high.

- EU AI Act Art. 73 – serious-incident reporting by providers of high-risk AI systems. Not applicable while no CBS system is high-risk; Annex III high-risk obligations apply from 2 December 2027 under Regulation (EU) 2026/1744 [verify].

- Cyber Security Act (Cyberbeveiligingswet, NIS2 implementation) – incident notification if CBS is designated an essential or important entity [verify].

- Regulation (EC) No 223/2009 and the CBS revision and correction policy [confirm] – correction of published statistics.

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Incident severity levels follow the shared impact scale: S1 critical (impact Severe), S2 high (Major), S3 medium (Moderate), S4 low (Minor or Negligible) [align mapping with AIMS-05-05].

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Decides with the incident lead which audiences must be informed; supplies facts; informs users of the system. |
| Communications | Drafts all external messages; chooses channels; keeps the message log. |
| AIGB chair | Approves external messages for S1 and S2 incidents. |
| DG | Informs the ministry and the CCS for S1 incidents; spokesperson for S1. |
| DPO | Decides on and makes GDPR notifications independently; these are not delayed by the approval route. |
| CISO | Makes security notifications (e.g. under the Cyber Security Act if applicable). |
| Head of Methodology | Decides on correction of published statistics and informs Eurostat where European statistics are affected. |
| Procurement | Notifies suppliers and enforces contractual incident duties. |

# 6  Procedure

## 6.1  External reporting channels (A.8.3)

Anyone affected by a CBS AI system must be able to report a problem easily. CBS provides:

- a feedback button on every AI-005 answer (“This answer is wrong or harmful”);

- the general CBS information service (web form, telephone, e-mail), with an “AI” category routed to the AIMS Manager;

- the contact point in each Algorithm Register entry;

- the DPO contact for privacy concerns, and the concern route in AIMS-02-04 AI Concern Reporting Procedure for staff and suppliers.

Reports are logged within [1 working day], acknowledged within [5 working days] and assessed under AIMS-05-05 AI Operation, Monitoring and Incident Procedure. Trends in external reports are part of monitoring in AIMS-10-01 AIMS Monitoring and KPI Framework.

## 6.2  Communication matrix

| Audience | When informed | Timing | Channel | Prepared by | Approved by |
|---|---|---|---|---|---|
| Internal users of the system | Any incident that affects use or output | Immediately; S1/S2 within 4 hours | Direct message; intranet | AI System Owner | AI System Owner |
| Public and statistics users | Published figure materially wrong; AI-005 gave harmful or widely wrong answers; system suspended | S1 same day; S2 within 2 working days | cbs.nl notice; correction in StatLine; AI-005 banner | Communications | AIGB chair (S1/S2); AI System Owner + Communications (S3/S4) |
| Dutch Data Protection Authority (AP) | Personal data breach not unlikely to cause risk | Within 72 hours of awareness | AP notification form | DPO | DPO |
| Data subjects | Breach likely to cause high risk to them | Without undue delay | Letter or e-mail | DPO; Communications | DPO |
| [Ministry of Economic Affairs – confirm] | S1 incidents; any incident likely to attract media or parliamentary attention | Same day (S1) | DG to ministry contact | AIMS Manager | DG |
| Central Commission for Statistics (CCS) | S1 incidents; incidents affecting quality of official statistics | Within 2 working days | Letter or meeting | AIMS Manager | DG |
| Eurostat | European statistics transmitted by CBS are affected | Per ESS revision practice [confirm] | ESS channel; revised transmission | Head of Methodology | Head of Methodology |
| Supplier | Incident caused by or involving supplier component (e.g. LLM in AI-004/AI-005) | Immediately | Contractual incident channel | Procurement; AI System Owner | AI System Owner |
| Market surveillance authority under the AI Act | Only if a system is high-risk and a serious incident occurs | Per Art. 73 [verify] | Prescribed form | AI Risk and Ethics Officer | AIGB chair |
| Algorithm Register | Incident changes how the system works or is suspended | Within [4 weeks] | Register update | AI System Owner | Per AIMS-07-01 |
| Works Council | Incident involving staff data (e.g. AI-004 logs) | Within 1 week | Meeting or letter | HR | DG |

## 6.3  Approval route

- The incident lead (AIMS-05-05 AI Operation, Monitoring and Incident Procedure) confirms the severity and the audiences using the matrix.

- Communications drafts the messages from the templates below, using facts confirmed by the AI System Owner.

- S1 and S2: the AIGB chair approves external messages; the DG is informed before publication. S3 and S4: AI System Owner and Communications approve.

- Legal notifications by the DPO or CISO run in parallel and are never held back for the approval route.

- Communications logs every message sent (date, audience, content, approver).

- After closure, the AIMS Manager checks whether communication was timely and correct and records lessons in AIMS-11-01 Nonconformity and Corrective Action Procedure or AIMS-11-02 Continual Improvement Register.

## 6.4  Message templates

| T1 Internal users | “[System ID and name] is [suspended / running with restrictions] since [time] because [short cause]. Please [use the fallback process / do not rely on output from period X]. Expected update: [time]. Contact: [AI System Owner].” |
|---|---|
| T2 Public correction of a statistic | “On [date] CBS published [statistic]. Because of an error in the automated [coding / editing / classification] step, [figure] was [too high / too low] by [x]. The corrected figure is [y]. CBS has [fixed the cause / added extra checks]. Earlier versions remain available in StatLine with a note.” |
| T3 AI-005 service notice | “The CBS AI assistant is temporarily unavailable / gave incorrect answers about [topic] between [time] and [time]. Please check figures in StatLine. We are sorry for any confusion.” |
| T4 Supplier notification | “Under [contract reference], CBS reports an incident involving [component] on [date and time]: [description]. We request [analysis, logs, corrective action] by [date] in line with the contract.” |
| T5 Ministry, CCS, Eurostat | “For your information: on [date] an incident occurred with AI system [ID], used in [process]. Impact: [statistics affected / none published]. Actions: [list]. CBS will report on the outcome by [date].” |

# 7  Records

- External reports received and responses – AIMS Manager.

- Communication log and approved messages per incident – Communications.

- Notifications to AP, data subjects and other authorities – DPO / CISO. Retention per AIMS-04-04 Control of Documented Information.

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-05-05 | AI Operation, Monitoring and Incident Procedure | Incident detection and handling; severity |
| AIMS-07-01 | AI Transparency Procedure | Register and transparency updates |
| AIMS-04-03 | AIMS Communication Plan | General communication plan |
| AIMS-02-04 | AI Concern Reporting Procedure | Concern reporting |
| AIMS-09-01 | AI Supplier and Customer Management Procedure | Supplier incident duties |
| AIMS-11-01 | Nonconformity and Corrective Action Procedure | Corrective action after incidents |
