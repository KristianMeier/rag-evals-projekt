Statistics Netherlands (CBS) – AI Management System (ISO/IEC 42001:2023)

Regulatory Crosswalk

| Document ID | AIMS-12-01 |
|---|---|
| Title | Regulatory Crosswalk |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 2026-12-10 |
| ISO/IEC 42001 reference | Clauses 4.1, 4.2 and 6.1 (legal and regulatory requirements); all clauses and Annex A controls mapped |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 2026-12-10 | AIMS Manager | First draft prepared in Session 5 (integration session) of the AIMS documentation project. |

# Purpose

This crosswalk shows how the requirements of ISO/IEC 42001:2023, as implemented in the CBS AIMS, relate to the legal and policy frameworks that apply to CBS: the EU AI Act, the GDPR and UAVG, BIO2/ISO/IEC 27001, the European Statistics Code of Practice and the Dutch Algorithm Framework and Algorithm Register. It helps CBS reuse evidence across frameworks, identify obligations that the AIMS does not cover by itself, and explain what ISO/IEC 42001 certification does and does not demonstrate.

# Scope

All ISO/IEC 42001 clauses 4–10 and Annex A controls as applied by CBS. The crosswalk indicates relationships; it is not legal advice and does not by itself establish compliance. Articles marked "(HR)" apply only to high-risk AI systems; because no CBS system is provisionally high-risk, they are used as good-practice references and to prepare for possible reclassification.

# References

EU AI Act (Regulation (EU) 2024/1689) as amended by the Digital Omnibus on AI; GDPR (Regulation (EU) 2016/679) and UAVG; BIO2 version 1.3 and ISO/IEC 27001:2022 / 27002:2022; CBS Act; Regulation (EC) No 223/2009 as amended; European Statistics Code of Practice (2017) – principles cited as P1–P15; Algorithm Framework (Algoritmekader, cited as "AF" with its topic areas) and Algorithm Register; IAMA; Whistleblower Protection Act; Cyberbeveiligingswet.

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. Abbreviations in this document: HR – applies to high-risk AI systems only; AF – Algorithm Framework; FRIA – fundamental rights impact assessment; GPAI – general-purpose AI; AP – Autoriteit Persoonsgegevens; RDI – Rijksinspectie Digitale Infrastructuur; Cbw – Cyberbeveiligingswet; OJ – Official Journal of the EU.

# Roles and responsibilities

The AIMS Manager maintains the crosswalk with input from [Legal Affairs – confirm], the DPO, the CISO and the AI Risk and Ethics Officer. It is reviewed at least every six months and after any relevant legal change; changes are approved by the AIGB. AI System Owners use it to identify obligations for their system in the impact assessment.

# Regulatory crosswalk

## Regulatory status (checked 10 December 2026)

Regulatory facts change frequently. The following status was checked online on the date of this version. Items marked [verify] could not be confirmed from primary sources and must be checked before approval.

Table 1 – Status of key regulatory items

| Item | Status | Verification |
|---|---|---|
| AI Act – general | Regulation (EU) 2024/1689 entered into force on 1 August 2024. Prohibitions and AI literacy (Art. 4) apply from 2 February 2025; GPAI obligations from 2 August 2025; Art. 50 transparency obligations from 2 August 2026. | Verified (Dec 2026) |
| Digital Omnibus on AI | Political agreement 7 May 2026; adopted by Parliament 16 June 2026 and Council 29 June 2026; in force since 27 July 2026. Reported as Regulation (EU) 2026/1744. | Dates verified; regulation number [verify] |
| High-risk application dates | Annex III (stand-alone) high-risk obligations postponed from 2 August 2026 to 2 December 2027; Annex I (product-embedded) to 2 August 2028. | Verified |
| Art. 50(2) marking | Grace period until 2 December 2026 for generative AI systems placed on the market before 2 August 2026; no grace period for later systems. CBS is not the provider of the LLM in AI-004; for AI-005 the provider role must be confirmed. | Verified; CBS role [verify] |
| Art. 4 AI literacy | Reformulated by the Omnibus (sources describe a softened duty to take measures for staff). Sources are not fully consistent. | [verify final text] |
| Harmonised standards | EN 18286:2026 (quality management system for AI Act purposes, Art. 17) published July 2026; reported as cited in the Official Journal on 14 October 2026. Other JTC 21 standards (e.g. prEN 18228 risk management) still in development. ISO/IEC 42001 is not a harmonised standard under the AI Act (adopted as EN ISO/IEC 42001:2026, technically identical to the 2023 edition). | EN 18286 publication verified; OJ citation [verify] |
| Dutch implementation | Draft Uitvoeringswet AI-verordening consulted from 20 April 2026; proposes the AP as central market surveillance authority and the RDI in a coordinating role. Not yet in force. | [verify status] |
| BIO2 | BIO2 version 1.3 published in the Government Gazette (Stcrt. 2026, 7416). The Cyberbeveiligingswet entered into force on 15 August 2026, making relevant BIO2 measures mandatory for government entities in scope. Next BIO2 version planned for end 2027. | Verified; CBS status under Cbw [verify] |
| Algorithm Register / Framework | Register uses publication standard 1.0; government working towards an auditable Algorithm Framework; decision on making a human rights impact assessment (IAMA) binding announced for end 2026. | [verify] |
| Certification | ISO/IEC 42006:2025 sets requirements for AIMS certification bodies. The Dutch Accreditation Council (RvA) has accredited certification bodies for ISO/IEC 42001 (first in December 2024). | Verified; check RvA register at selection |
| European statistics | Regulation (EC) No 223/2009 amended by Regulation (EU) 2024/3018; European Statistics Code of Practice, 2017 edition, is current. | Verified |

## Crosswalk – clauses 4 to 10

Table 2 – ISO/IEC 42001 clauses mapped to other frameworks

| ISO/IEC 42001 | Topic | EU AI Act | GDPR / UAVG | BIO2 / ISO/IEC 27001 | ES Code of Practice | Algorithm Framework / Register | CBS document |
|---|---|---|---|---|---|---|---|
| Clause 4 – Context |  |  |  |  |  |  |  |
| 4.1 | Context and CBS role per AI system | Art. 2 (scope), Art. 3 (definitions: provider, deployer), Art. 6 and Annex III (classification), Art. 25 | Art. 24 (controller responsibility) | 27001 cl. 4.1 | P1 Professional independence; P1bis Coordination | AF: Governance; role determination | AIMS-01-01 |
| 4.2 | Interested parties and requirements | Art. 26(7) (informing workers), Art. 50 (persons interacting with AI) | Art. 12–14 (data subjects) | 27001 cl. 4.2 | P6 Impartiality; P11 Relevance (users) | AF: Fundamental rights; stakeholder involvement | AIMS-01-02 |
| 4.3 | Scope | Art. 2; Art. 3(1) AI system definition | Art. 30 (records of processing) | 27001 cl. 4.3 | — | Algorithm Register scope (impactful algorithms) | AIMS-01-03; AIMS-05-06 |
| 4.4 | AIMS and processes | Art. 17 (QMS – high-risk providers only) | Art. 24 | 27001 cl. 4.4 | P4 Commitment to quality | AF: Governance | AIMS-00-01 |
| Clause 5 – Leadership |  |  |  |  |  |  |  |
| 5.1 | Leadership and commitment | Art. 4 (AI literacy, as amended), Art. 26(1)–(2) | Art. 24; Art. 38 (support DPO) | 27001 cl. 5.1; BIO2 governance measures | P1; P3 Adequacy of resources; P4 | AF: Governance (accountability) | AIMS-00-01; AIMS-02-02 |
| 5.2 | AI policy | Art. 4; Art. 17(1)(a) (HR) | Art. 24(2) (data protection policies) | 27001 cl. 5.2; 27002 5.1 | P4 (quality policy) | AF: Governance | AIMS-02-01 |
| 5.3 | Roles and authorities | Art. 26(2) (competent persons for oversight) | Art. 37–39 (DPO) | 27001 cl. 5.3; 27002 5.2 | P1 (head of NSI responsibilities) | AF: Governance (roles) | AIMS-02-02 |
| Clause 6 – Planning |  |  |  |  |  |  |  |
| 6.1.1–6.1.3 | AI risk assessment and treatment; SoA | Art. 9 (risk management, HR); Art. 5 (prohibited practices check) | Art. 25 (by design); Art. 32 (security of processing) | 27001 cl. 6.1.2–6.1.3 (incl. SoA) | P4; P7 Sound methodology | AF: risk management; Fundamental rights | AIMS-03-01; AIMS-03-02; AIMS-03-03 |
| 6.1.4 | AI system impact assessment | Art. 27 (FRIA – public deployers of HR systems); Art. 9(9) | Art. 35 (DPIA); Art. 36 | — | P5 Confidentiality; P6 | IAMA; AF: Fundamental rights | AIMS-03-04; AIMS-03-05 |
| 6.2–6.3 | Objectives and planning of changes | — | — | 27001 cl. 6.2–6.3 | P4 | — | AIMS-03-06 |
| Clause 7 – Support |  |  |  |  |  |  |  |
| 7.1 | Resources | Art. 26(1)–(2) | — | 27001 cl. 7.1 | P3 | — | AIMS-04-01 |
| 7.2–7.3 | Competence and awareness | Art. 4 (AI literacy); Art. 26(2) | Art. 39(1)(b) (awareness, training) | 27001 cl. 7.2–7.3; 27002 6.3 | P3; P7 | AF: AI literacy guidance | AIMS-04-02 |
| 7.4 | Communication | Art. 50; Art. 26(11) (inform affected persons, HR) | Art. 12–14 | 27001 cl. 7.4 | P6; P15 Accessibility and clarity | Algorithm Register publication | AIMS-04-03 |
| 7.5 | Documented information | Art. 11, 18 (HR documentation); Art. 12, 19, 26(6) (logs) | Art. 5(2) accountability; Art. 30 | 27001 cl. 7.5; 27002 5.33 | P8; P14 (reproducibility) | AF: documentation; Public Records Act | AIMS-04-04 |
| Clause 8 – Operation |  |  |  |  |  |  |  |
| 8.1 | Operational planning and control | Art. 8–15 (HR requirements, used as reference); Art. 26 | Art. 25 | 27001 cl. 8.1; 27002 8.25 | P7; P8 Appropriate statistical procedures | AF: life cycle phases | AIMS-05-01 |
| 8.2–8.3 | Operational risk assessment and treatment | Art. 9 (HR) | Art. 32 | 27001 cl. 8.2–8.3 | P4 | AF: risk management | AIMS-03-02 |
| 8.4 | Operational impact assessment | Art. 27 (HR) | Art. 35(11) (review of DPIA) | — | P5 | IAMA (repeat on change) | AIMS-03-04; AIMS-03-05 |
| Clause 9 – Performance evaluation |  |  |  |  |  |  |  |
| 9.1 | Monitoring and measurement | Art. 26(5) (deployer monitoring, HR); Art. 72 (post-market monitoring, HR providers) | Art. 24(1) (review measures) | 27001 cl. 9.1 | P4; P12 Accuracy and reliability | AF: monitoring | AIMS-10-01 |
| 9.2 | Internal audit | — | Art. 39(1)(b) (DPO monitoring) | 27001 cl. 9.2; 27002 5.35 | P4 (quality reviews) | AF: auditable framework [verify] | AIMS-10-02 |
| 9.3 | Management review | — | — | 27001 cl. 9.3 | P4 | — | AIMS-10-03 |
| Clause 10 – Improvement |  |  |  |  |  |  |  |
| 10.1 | Continual improvement | — | — | 27001 cl. 10.1 | P4 | — | AIMS-11-02 |
| 10.2 | Nonconformity and corrective action | Art. 20 (corrective actions, HR providers); Art. 73 (serious incidents, HR) | Art. 33–34 (breaches) | 27001 cl. 10.2; 27002 5.24–5.27; Cbw incident reporting | P4; P6 (errors corrected and publicised) | — | AIMS-11-01 |

## Crosswalk – Annex A controls

Table 3 – Annex A controls mapped to other frameworks

| ISO/IEC 42001 | Topic | EU AI Act | GDPR / UAVG | BIO2 / ISO/IEC 27001 | ES Code of Practice | Algorithm Framework / Register | CBS document |
|---|---|---|---|---|---|---|---|
| A.2 Policies related to AI |  |  |  |  |  |  |  |
| A.2.2–A.2.4 | AI policy, alignment, review | Art. 4; Art. 17(1) (HR) | Art. 24(2) | 27002 5.1 | P4 | AF: Governance | AIMS-02-01 |
| A.3 Internal organisation |  |  |  |  |  |  |  |
| A.3.2 | AI roles and responsibilities | Art. 26(2); Art. 14 (oversight persons, HR) | Art. 37–39 | 27002 5.2, 5.3 | P1 | AF: Governance | AIMS-02-02 |
| A.3.3 | Reporting of concerns | Art. 87 (whistleblower protection applies to AI Act breaches) | — | 27002 6.8 (event reporting) | — | Wet bescherming klokkenluiders | AIMS-02-04 |
| A.4 Resources for AI systems |  |  |  |  |  |  |  |
| A.4.2–A.4.5 | Resource, data, tooling and computing documentation | Art. 10 (data, HR); Art. 11 and Annex IV (HR) | Art. 30 | 27002 5.9 (inventory), 8.6 (capacity), 5.23 (cloud) | P3; P10 Cost effectiveness | AF: Data; Technical robustness | AIMS-04-01; AIMS-06-01 |
| A.4.6 | Human resources | Art. 4; Art. 26(2) | — | 27002 6.1–6.3 | P3 | AF: AI literacy | AIMS-04-01; AIMS-04-02 |
| A.5 Assessing impacts |  |  |  |  |  |  |  |
| A.5.2–A.5.5 | Impact assessment process, documentation, individuals, society | Art. 27 (FRIA, HR); Art. 6(3)–(4) (documenting non-high-risk assessment) | Art. 35–36 (DPIA) | — | P5; P6 | IAMA; AF: Fundamental rights | AIMS-03-04; AIMS-03-05 |
| A.6 AI system life cycle |  |  |  |  |  |  |  |
| A.6.1.2–A.6.1.3 | Responsible development objectives and processes | Art. 8–15 (HR, as reference); Art. 17 (HR) | Art. 25 (by design and default) | 27002 8.25 (secure development life cycle) | P7; P8 | AF: life cycle | AIMS-05-01; AIMS-02-03 |
| A.6.2.2–A.6.2.3 | Requirements; design documentation | Art. 9, 13, 14, 15 (HR); Art. 11 (HR) | Art. 25 | 27002 8.26, 8.27 | P7 | AF: Technical robustness; Human oversight | AIMS-05-02 |
| A.6.2.4 | Verification and validation | Art. 9(6)–(8) testing; Art. 15 accuracy (HR) | — | 27002 8.29 (security testing) | P7; P12 | AF: validation, bias testing | AIMS-05-03 |
| A.6.2.5 | Deployment | Art. 16, 43, 49 (HR conformity, registration) | — | 27002 8.31, 8.32 (change management) | P8; P14 (trend breaks) | Algorithm Register update | AIMS-05-04 |
| A.6.2.6 | Operation and monitoring | Art. 26(5) (HR); Art. 72 (HR) | Art. 32(1)(d) | 27002 8.16 (monitoring) | P4; P12 | AF: monitoring | AIMS-05-05 |
| A.6.2.7 | Technical documentation | Art. 11, Annex IV; Art. 13 (instructions for use) (HR) | Art. 30 | 27002 5.37 | P15 (metadata) | Register publication standard | AIMS-05-02; AIMS-05-06 |
| A.6.2.8 | Event logs | Art. 12, 19; Art. 26(6) (HR) | Art. 5(2); Art. 32 | 27002 8.15 (logging) | P8 | AF: traceability | AIMS-05-05 |
| A.7 Data for AI systems |  |  |  |  |  |  |  |
| A.7.2–A.7.3 | Data for development; acquisition | Art. 10(2)–(3) (HR) | Art. 5, 6, 9, 89; UAVG Art. 24 [verify] | 27002 5.12, 5.14 | P2 Mandate for data collection; P9 Non-excessive burden | AF: Data | AIMS-06-01 |
| A.7.4–A.7.5 | Data quality; provenance | Art. 10(2)–(5) (HR) | Art. 5(1)(d) accuracy | 27002 5.33 | P7; P12 | AF: Data | AIMS-06-01; AIMS-06-02 |
| A.7.6 | Data preparation | Art. 10(2)(c) (HR) | Art. 25; Art. 89(1) (pseudonymisation) | 27002 8.11 (data masking) | P5; P8 | AF: Data | AIMS-06-01 |
| A.8 Information for interested parties |  |  |  |  |  |  |  |
| A.8.2 | Documentation and information for users | Art. 13 (HR); Art. 50(1) (inform persons interacting with AI) | Art. 13–14 | — | P15 | Algorithm Register | AIMS-07-01 |
| A.8.3 | External reporting of adverse impacts | Art. 85 (complaint to market surveillance authority); Art. 86 (explanation, HR) | Art. 77 (complaint to AP) | — | P6 | Register contact point | AIMS-07-02 |
| A.8.4 | Communication of incidents | Art. 73 (HR); Art. 26(5) (HR) | Art. 33–34 | 27002 5.24–5.26; Cbw reporting | P6 (errors publicised) | — | AIMS-07-02; AIMS-05-05 |
| A.8.5 | Information for interested parties | Art. 50(1), (2), (4) | Art. 12–14 | — | P6; P15 | Algorithm Register | AIMS-07-01 |
| A.9 Use of AI systems |  |  |  |  |  |  |  |
| A.9.2–A.9.3 | Responsible use processes and objectives | Art. 26 (HR); Art. 4 | Art. 22 (automated decisions) | 27002 5.10 (acceptable use) | P7; P8 | AF: Human oversight | AIMS-08-01; AIMS-08-02 |
| A.9.4 | Intended use | Art. 3(12); Art. 25(1) (repurposing makes deployer a provider) | Art. 5(1)(b) (purpose limitation) | — | P7 | AF: purpose | AIMS-08-01; AIMS-08-02; AIMS-05-02 |
| A.10 Third-party and customer relationships |  |  |  |  |  |  |  |
| A.10.2 | Allocating responsibilities | Art. 25 (value chain); Art. 53(1)(b) (GPAI downstream information) | Art. 26, 28 (joint controllers, processors) | 27002 5.19–5.20 | P1 (independence) | AF: Public procurement (contract terms) | AIMS-09-01; AIMS-09-02 |
| A.10.3 | Suppliers | Art. 25(4); Art. 53–55 (GPAI providers) | Art. 28; Ch. V (transfers) | 27002 5.21–5.23; BIO2 cloud measures | P1; P10 | AF: Public procurement | AIMS-09-01; AIMS-09-02 |
| A.10.4 | Customers | Art. 50 | — | — | P11; P15 | — | AIMS-09-01 |
| CBS-specific controls (AIMS-03-03) |  |  |  |  |  |  |  |
| CBS-C01–C07 | Disclosure control, trend breaks, validation, reproducibility, external AI restriction, register, independence | — | Art. 5, 89 | 27002 5.14, 5.34 | P1, P5, P6, P7, P12, P14 | Algorithm Register | AIMS-03-03 |

## AI Act obligations per CBS AI system (provisional)

Table 4 – Provisional AI Act position per system (to be confirmed in each impact assessment)

| System | CBS role | Provisional classification | Main obligations applicable now |
|---|---|---|---|
| AI-001 | Developer/provider and deployer (internal use) | Not high-risk (statistical production, no decisions on individuals) [confirm via impact assessment] | Art. 4; GDPR Art. 89 safeguards; Algorithm Register (assess category) |
| AI-002 | Developer/provider and deployer | Not high-risk [confirm] | Art. 4; GDPR Art. 89; no use of imputed values for decisions on individuals |
| AI-003 | Developer/provider and deployer | Not high-risk [confirm] | Art. 4; lawfulness of web scraping (database rights, terms) [verify] |
| AI-004 | Deployer (supplier is provider of the GPAI model and system) | Not high-risk; limited-risk transparency | Art. 4; Art. 50(4) if AI-generated text is published to inform the public without human editorial review; supplier GPAI obligations (Art. 53) relevant to contract |
| AI-005 | Deployer and integrator; possibly provider if put into service under CBS name [verify] | Not high-risk; transparency obligations | Art. 50(1) (inform users they interact with AI), Art. 50(2) if CBS is provider of a generative system; Art. 4 |
| AI-006 | Developer (experimental) | Not high-risk [confirm]; research exemption Art. 2(6)/(8) may apply before deployment [verify] | Art. 4; data licence terms of imagery |

Art. 50 obligations have applied since 2 August 2026. AI-004 (pilot) and AI-005 (planned) must therefore meet transparency requirements at go-live, independent of the AIMS certification timeline.

## What ISO/IEC 42001 certification does and does not prove

Accredited certification against ISO/IEC 42001 shows that an independent certification body, operating under ISO/IEC 17021-1 and ISO/IEC 42006 and accredited by the RvA (or another signatory accreditation body), has found that CBS operates a management system for AI that conforms to the standard within the certified scope, and that it is maintained through annual surveillance audits.

Table 5 – Value and limits of certification

| Certification does demonstrate | Certification does not demonstrate |
|---|---|
| That CBS has a systematic, documented and audited way of identifying AI risks, assessing impacts and selecting controls. | That any individual AI system is accurate, fair, safe or lawful; certification is of the management system, not a product certification. |
| That roles, responsibilities and top-management oversight of AI are defined and working. | Conformity with the AI Act. ISO/IEC 42001 is not a harmonised standard and gives no presumption of conformity under Art. 40. |
| That legal requirements are identified and considered in risk treatment (useful evidence for supervisors and the CCS). | That the Art. 17 quality management system for high-risk providers is met; the Commission considered ISO/IEC 42001 not fully aligned with Art. 17, and EN 18286 was developed for that purpose. |
| That CBS monitors performance, audits itself and improves continually. | Compliance with the GDPR, BIO2 or the CBS Act; these have their own supervisors (AP for the GDPR, the competent Cbw supervisor for BIO2 measures, the CCS for statistical matters). |
| Good alignment with AI Act concepts (risk management, data governance, logging, human oversight, transparency) – a solid basis for future obligations. | That controls outside the certified scope, or AI systems added after the audit, are managed. |

CBS therefore treats certification as evidence of good governance and as a foundation for AI Act compliance, not as proof of compliance. Legal compliance per system is established through the impact assessment (AIMS-03-04 AI System Impact Assessment Procedure) and, if a system were ever classified as high-risk, through the provider or deployer obligations of the AI Act, for which EN 18286 and other harmonised standards would be the reference.

# Records

- Approved versions of the crosswalk with date of regulatory check.

- Log of legal changes reviewed and resulting AIMS changes.

- Sources consulted for each regulatory status update.

# Related documents

- AIMS-00-01 AIMS Manual

- AIMS-01-01 Context Analysis

- AIMS-03-03 Statement of Applicability

- AIMS-03-04 AI System Impact Assessment Procedure

- AIMS-07-01 AI Transparency Procedure

- AIMS-09-01 AI Supplier and Customer Management Procedure

- AIMS-12-02 Implementation Roadmap

# Open items

| No. | Item | Owner |
|---|---|---|
| 1 | Confirm number of the Digital Omnibus regulation and final wording of Art. 4. | [Legal Affairs – confirm] |
| 2 | Confirm OJ citation of EN 18286 and status of other JTC 21 standards. | AIMS Manager |
| 3 | Confirm CBS role (deployer or provider) for AI-005 and resulting Art. 50 obligations. | AI System Owner (AI-005) |
| 4 | Confirm CBS status under the Cbw and the national AI Act implementation act. | CISO; [Legal Affairs – confirm] |
| 5 | Confirm CBS Act articles on confidentiality and UAVG articles on statistical processing. | DPO |
| 6 | Confirm whether the IAMA becomes binding for government bodies. | AI Risk and Ethics Officer |
