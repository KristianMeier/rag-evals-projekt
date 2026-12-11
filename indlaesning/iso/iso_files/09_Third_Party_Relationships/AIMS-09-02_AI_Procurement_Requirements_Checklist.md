Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI Procurement Requirements Checklist

AIMS-09-02

| Field | Value |
|---|---|
| Document ID | AIMS-09-02 |
| Title | AI Procurement Requirements Checklist |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | Procurement |
| Approver (role) | AIMS Manager |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.10.2, A.10.3 (A.10.4 indirectly) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | Procurement | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose and use

This checklist lists the requirements that Statistics Netherlands (CBS) sets when procuring AI systems, AI services, data for AI and AI development services. It is used by Procurement and the AI System Owner in the due diligence, tender and contract steps of AIMS-09-01 AI Supplier and Customer Management Procedure, and is kept in the supplier file as evidence for ISO/IEC 42001 Annex A.10.3.

How to use: select the supplier category (A – LLM/AI service provider; B – cloud ML platform; C – data provider; D – external developer/consultant; see AIMS-09-01 Table 6-2). Columns A–D show whether a requirement is M (mandatory, knock-out if not met), R (recommended, scored) or – (not applicable). Record the evidence or contract clause and tick when met. Deviations from mandatory requirements need approval of the AIGB with a risk entry in AIMS-03-02 AI Risk Register and Treatment Plan.

Contract basis: the applicable Dutch government terms – ARBIT-2022 for IT, ARVODI-2025 for services, ARIV-2026 for other purchases [verify applicability to CBS] – supplemented by AI clauses based on the EU model contractual clauses for AI procurement (MCC-AI, February 2025 version; light version for non-high-risk AI, high-risk version where an IAIA classifies a system as high-risk) [verify for newer versions before each tender]. ISO/IEC 42001 Annex A.10.2–A.10.3 apply.

| Field | Entry |
|---|---|
| Procurement / contract reference |  |
| Supplier and product/service |  |
| Supplier category | ☐ A   ☐ B   ☐ C   ☐ D |
| AI system(s) concerned |  |
| AI Act role of supplier / CBS |  |

## 1.1  Transparency and documentation

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 1 | Supplier provides documentation of the system or model: purpose, capabilities, limitations, known risks, performance metrics and intended use. | M | R | – | M |  | ☐ |
| 2 | For general-purpose AI models: technical documentation and information for downstream providers (AI Act Art. 53) and the summary of training content are available. | M | – | – | – |  | ☐ |
| 3 | Supplier declares its AI Act role and the classification of the system; confirms that no prohibited practice is involved. | M | R | – | R |  | ☐ |
| 4 | Supplier supports CBS transparency obligations (Art. 50): means to inform users of AI interaction and machine-readable marking of generated content. | M | – | – | R |  | ☐ |
| 5 | Deliverables include source code, model artefacts, documentation and test evidence sufficient for CBS to maintain and explain the system (AIMS-05-02). | – | – | – | M |  | ☐ |

## 1.2  Data use and training on CBS data

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 6 | CBS data (prompts, inputs, outputs, files, logs, feedback) are not used to train, fine-tune or improve supplier models or services, unless CBS gives explicit written consent per case. Prohibited by default. | M | M | – | M |  | ☐ |
| 7 | Retention of CBS data by the supplier is zero or limited to the minimum needed for the service; retention periods are stated; abuse-monitoring access by supplier staff is excluded or contractually restricted for confidential data. | M | M | – | – |  | ☐ |
| 8 | Processor agreement under GDPR Art. 28; sub-processors listed with prior notification of changes. | M | M | R | M |  | ☐ |
| 9 | Confidentiality obligations equivalent to the CBS Act; supplier staff with access sign confidentiality declarations. | M | M | – | M |  | ☐ |
| 10 | Lawful acquisition and licence: supplier confirms rights to supply the data and permitted statistical use; provenance documented (AIMS-06-02). | – | – | M | – |  | ☐ |
| 11 | Outputs generated for CBS are owned by or freely usable by CBS; supplier indemnifies CBS against third-party IP claims. | M | – | R | M |  | ☐ |

## 1.3  Security

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 12 | Supplier meets BIO2 (version 1.3) measures relevant to the service, or equivalent ISO/IEC 27001 certification with a statement of applicability covering the service. | M | M | R | R |  | ☐ |
| 13 | Encryption of data in transit and at rest; CBS-managed keys for confidential data where available. | M | M | – | – |  | ☐ |
| 14 | Protection against AI-specific threats (prompt injection, data poisoning, model extraction) is described and tested. | M | R | – | R |  | ☐ |
| 15 | Access control with multi-factor authentication, logging of access to CBS data and availability of logs to CBS. | M | M | – | M |  | ☐ |
| 16 | Secure development and supply-chain practices (dependency management, signed artefacts). | R | R | – | M |  | ☐ |

## 1.4  Location of processing and sovereignty

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 17 | Processing and storage of CBS data take place within the EU/EEA; no transfer outside without CBS approval and a valid transfer mechanism. | M | M | R | M |  | ☐ |
| 18 | Supplier discloses exposure to non-EU laws that could compel access to CBS data and its policy for such requests (including notification of CBS where legally possible). | M | M | – | – |  | ☐ |
| 19 | Preference for EU-based or open-source solutions is considered in award criteria (government-wide position on generative AI). | R | R | – | – |  | ☐ |

## 1.5  Audit and information rights

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 20 | CBS, its auditors and supervisory authorities have the right to audit or obtain independent assurance reports (e.g. ISO/IEC 42001 or 27001 certificates, SOC 2 Type II) at least annually. | M | M | R | R |  | ☐ |
| 21 | Supplier cooperates with CBS impact assessments and provides information needed for the DPIA and IAIA (AIMS-03-05). | M | M | R | M |  | ☐ |

## 1.6  Incident notification

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 22 | Supplier notifies CBS of security incidents, personal data breaches and AI incidents (e.g. harmful outputs, model failures) without undue delay and at the latest within [24] hours of discovery; provides root cause and remediation. | M | M | R | M |  | ☐ |
| 23 | Named contact points and escalation route; supplier participates in incident handling under AIMS-05-05. | M | M | R | M |  | ☐ |

## 1.7  Model and service change notification

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 24 | Supplier notifies CBS at least [60] days in advance of model version changes, retirement of models, material changes in behaviour, terms or sub-processors. | M | R | R | – |  | ☐ |
| 25 | CBS can pin a model version for a defined period to allow re-validation before switching. | M | – | – | – |  | ☐ |
| 26 | Changes to data source structure or availability are notified where the supplier is aware of them. | – | – | R | – |  | ☐ |

## 1.8  Quality, bias and robustness testing

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 27 | Supplier provides results of evaluations for accuracy, robustness and bias relevant to the CBS use case (e.g. Dutch-language performance), and allows CBS to run its own tests. | M | – | – | M |  | ☐ |
| 28 | Data quality characteristics (completeness, timeliness, coverage) are specified and reported. | – | – | M | – |  | ☐ |
| 29 | Supplier reports energy use or carbon footprint of the service where available. | R | R | – | – |  | ☐ |

## 1.9  Exit

| # | Requirement | A | B | C | D | Evidence / clause ref. | Met |
|---|---|---|---|---|---|---|---|
| 30 | Exit plan agreed before go-live; transition support at agreed rates. | M | M | R | R |  | ☐ |
| 31 | At termination the supplier returns or deletes all CBS data (including logs, embeddings and fine-tuning data) and provides written confirmation within [30] days. | M | M | M | M |  | ☐ |
| 32 | CBS can export its configurations, prompts, evaluation sets and documentation in open formats. | M | M | – | M |  | ☐ |

# 2  Outcome and sign-off

| Item | Entry |
|---|---|
| All mandatory requirements met? | ☐ Yes   ☐ No – deviations listed below |
| Deviations and risk IDs (AIMS-03-02) |  |
| Procurement – name of role, date |  |
| AI System Owner – date |  |
| CISO / DPO review (where applicable) – date |  |
| AIGB approval (Category A or deviations) – date |  |

Related documents: AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-06-01 Data Management for AI Procedure; AIMS-06-02 Data Quality and Provenance Standard; AIMS-08-01 AI Acceptable Use Policy. Open items: confirm applicable government terms for CBS; confirm notification periods [24 hours] and [60 days]; check for newer MCC-AI versions.
