Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

AI Transparency Procedure

| Document ID | AIMS-07-01 |
|---|---|
| Title | AI Transparency Procedure |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.8.2, A.8.5; EU AI Act Art. 50 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

Public trust in official statistics depends on users being able to understand how figures are made. This procedure sets out what CBS tells users of its AI systems and other interested parties about those systems, where it is published, who is responsible and how it is kept up to date. It covers internal user documentation, the Dutch Algorithm Register, disclosure in methodological descriptions, and the transparency duties of Article 50 of the EU AI Act for AI-004 and AI-005.

# 2  Scope

All AI systems in AIMS-05-06 AI System Inventory. Disclosure in methodological descriptions applies to AI systems used in the production of official statistics (currently AI-001, AI-002 and AI-003, and AI-006 if it moves to production). Article 50 measures apply to AI-004 and AI-005 and to any future system that interacts directly with people or generates content.

# 3  References

| Reference | Relevance |
|---|---|
| ISO/IEC 42001 Annex A.8.2 | System documentation and information for users |
| ISO/IEC 42001 Annex A.8.5 | Information for interested parties |
| EU AI Act Art. 50 | Transparency for AI interacting with people, AI-generated content and deep fakes; applies since 2 August 2026. Providers of generative systems already on the market before that date had until 2 December 2026 for machine-readable marking (Regulation (EU) 2026/1744). Commission guidelines on Art. 50 adopted July 2026 [verify reference and any code of practice]. |
| Algorithm Register guidance (Handreiking Algoritmeregister, BZK) and publication standard | Categories of algorithms to publish and the content of a register entry [verify current version] |
| Algorithm Framework (Algoritmekader) | Government requirements on transparency of algorithms |
| European Statistics Code of Practice; Regulation (EC) No 223/2009 | Accessibility and clarity, metadata and quality reporting |
| Open Government Act (Woo) | Active disclosure and requests for information |

There is currently no statutory obligation for CBS to publish in the Algorithm Register [verify]; publication is a central government commitment that CBS adopts as policy.

# 4  Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. User documentation is the information a person needs to use or oversee an AI system correctly. Algorithm Register is the Dutch government register at algoritmes.overheid.nl.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Accountable for complete and correct information about their system; drafts user documentation and register entries; triggers updates on change. |
| AI Development Team | Provides technical facts (performance, data, limitations); implements AI disclosure and marking in AI-004 and AI-005. |
| Head of Methodology | Approves wording on AI in methodological descriptions and quality reports. |
| Communications | Edits public texts into plain language; manages publication on cbs.nl and in the Algorithm Register. |
| AIMS Manager | Keeps the transparency overview; checks entries are current in the annual review. |
| DPO / CISO | Check that published information reveals no personal data or security-sensitive details. |
| AIGB chair | Approves first publication of a register entry and the AI-005 disclosure design. |

# 6  Procedure

## 6.1  Transparency overview

| System | Users | Internal documentation | External information |
|---|---|---|---|
| AI-001 | Coders, survey statisticians | User guide; threshold note; model card | Algorithm Register; methodological description |
| AI-002 | Statistical analysts | User guide; imputation flags explained; model card | Algorithm Register; methodological description |
| AI-003 | Price analysts | User guide; model card | Algorithm Register; CPI methodology |
| AI-004 | All pilot users | Quick guide; acceptable use; in-tool notices | Algorithm Register when in production; AI statement on cbs.nl |
| AI-005 | Public; reviewers | Reviewer guide; model card | In-chat disclosure; FAQ; Algorithm Register before launch |
| AI-006 | Researchers | Experiment log; model card | None while experimental; reassess at pilot |

## 6.2  Information for users (A.8.2)

Before deployment (AIMS-05-04 AI Deployment and Release Procedure), every AI system has user documentation that is approved by the AI System Owner. It contains at least:

- intended purpose and uses that are not allowed;

- how the system works in plain terms, including what data it uses;

- performance and known limitations (for example accuracy by ISCO level for AI-001, languages and topics AI-005 cannot handle);

- how to read the output (confidence scores, flags, source citations);

- the user’s oversight duties and how to override or escalate (AIMS-08-02 Human Oversight Procedure);

- what to do when something goes wrong and whom to contact;

- version of the system and date of the documentation.

User documentation is updated with every release that changes behaviour, and users are told what changed.

## 6.3  Information for interested parties (A.8.5)

CBS maintains a public page “AI at CBS” on cbs.nl listing all AI systems in production or public pilot, with a short description, purpose, human oversight and links to the Algorithm Register and methodology. An annual AI transparency statement is included in the CBS annual report. Interested parties such as the CCS, Eurostat, researchers and journalists can ask questions through the general CBS information service, which routes AI questions to the AIMS Manager. Requests under the Woo follow the standard CBS process.

## 6.4  Publication in the Algorithm Register

### 6.4.1  Criteria

The AI System Owner determines the register category at the design gate using the government guidance: category A (high-risk under the AI Act), B (impactful algorithms affecting citizens or organisations), C (other reasons to publish, such as public interest) or D (exemption applies). As CBS does not take decisions about individuals, its systems are expected to fall in category C. CBS policy goes beyond the minimum:

- every AI system used in the production of official statistics is published (AI-001, AI-002, AI-003);

- every AI system that interacts with the public is published before launch (AI-005);

- internal tools are published when they move from pilot to production (AI-004);

- experimental systems are not published but listed in the inventory; this is reassessed at the pilot gate (AI-006);

- if the impact assessment classifies a system as high-risk or as impactful (A or B), the stricter rules of the guidance apply.

### 6.4.2  Content

Entries follow the current publication standard [verify version]. The minimum content is: name and organisation; short description and purpose; status; what the system does in the process; human intervention; data sources and legal basis; risk management and assessments performed (impact assessment, DPIA, IAMA where done); links to methodology; contact point. Texts are written in Dutch at language level B1, with an English summary.

### 6.4.3  Responsibility and update cycle

| Trigger | Action and deadline |
|---|---|
| New system approved for production or public pilot | Entry drafted by AI System Owner, edited by Communications, checked by DPO/CISO, approved by AIGB chair; published before go-live. |
| Significant change (purpose, data, model type, oversight) | Entry updated within [4 weeks] after release. |
| Incident with public impact | Entry reviewed as part of AIMS-07-02. |
| Annual review | AIMS Manager checks all entries against the inventory each [Q1]. |
| Decommissioning | Status set to “out of use” with date; entry kept for history. |

## 6.5  Disclosure in methodological descriptions (AI-001 to AI-003)

When AI contributes to an official statistic, users must be able to see that and judge its effect on quality. The methodological description on cbs.nl and, where relevant, the ESS quality report state:

- in which process step AI is used (coding, editing and imputation, classification) and what it replaced or supports;

- the share of records handled automatically and the share reviewed by people (for example the percentage of answers coded automatically above the confidence threshold in AI-001);

- how quality is measured and the latest results (for example agreement with expert coding on a blind sample);

- known limitations and their possible effect on the statistic;

- how model changes are managed and whether they can cause breaks in series, with a note in the StatLine table when a break occurs.

The Head of Methodology approves this text. It is updated with each major model change and checked at least annually.

## 6.6  AI Act Article 50 – AI-004 and AI-005

| Obligation | AI-004 Internal generative assistant | AI-005 Public AI search/chat assistant |
|---|---|---|
| People are informed that they interact with AI (Art. 50(1), provider duty) | Supplier is provider. CBS additionally labels the tool “AI assistant” in the interface and explains it in Tier 1 training. | CBS is expected to be provider of the chat system it builds on a third-party model [confirm in impact assessment]. Clear notice before the first question and in every answer that the user is talking to an AI system, not a person. |
| Machine-readable marking of AI-generated content (Art. 50(2), provider duty) | Supplier responsibility; Procurement checks compliance via AIMS-09-02. | Answers carry machine-readable marking where technically feasible (e.g. metadata); must comply at launch, no transition period for new systems. |
| Disclosure of AI-generated text published to inform the public (Art. 50(4), deployer duty) | CBS does not publish AI-generated text without human review and editorial responsibility; staff follow the disclosure rule in AIMS-08-01. | Answers are generated content shown to the public; labelled as AI-generated with links to the authoritative StatLine source. |
| Deep fakes (images, audio, video) | Not allowed without labelling; see AIMS-08-01. | Not in scope; system produces text only. |

Information is given clearly, at the latest at the first interaction, and in an accessible way. Example notices: “You are chatting with the CBS AI assistant. Answers are generated automatically and may contain errors. Always check figures in StatLine.” / “Je chat met de AI-assistent van CBS. Antwoorden worden automatisch gemaakt en kunnen fouten bevatten. Controleer cijfers altijd in StatLine.”

# 7  Records

- Approved user documentation per system and version – AI System Owner.

- Algorithm Register entries (exported versions) and approvals – Communications.

- Approved methodological texts on AI – Head of Methodology.

- Evidence of Art. 50 implementation (screenshots, test results) – AI System Owner of AI-004/AI-005. Retention per AIMS-04-04 Control of Documented Information.

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-05-06 | AI System Inventory | Source of systems and categories |
| AIMS-05-04 | AI Deployment and Release Procedure | Documentation required before release |
| AIMS-07-02 | AI Incident Communication and External Reporting | Communication after incidents |
| AIMS-08-01 | AI Acceptable Use Policy | Staff disclosure of AI use |
| AIMS-08-02 | Human Oversight Procedure | Oversight described to users |
| AIMS-12-01 | Regulatory Crosswalk | Art. 50 in the regulatory crosswalk |
