Statistics Netherlands (CBS)

AI Management System – ISO/IEC 42001:2023

AI Risk Register and Treatment Plan

AIMS-03-02

| Field | Value |
|---|---|
| Document ID | AIMS-03-02 |
| Title | AI Risk Register and Treatment Plan |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AI Risk and Ethics Officer |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clauses 6.1.2, 6.1.3, 8.2, 8.3; Annex A references per risk |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AI Risk and Ethics Officer | Initial draft for review |
|  |  |  |  |
|  |  |  |  |

This is an illustrative model document prepared as part of a documented AI management system for CBS. Text in [square brackets] is a placeholder to be confirmed by CBS; open items are listed at the end of the document.

# 1  Purpose

This register records the AI risks and opportunities identified for Statistics Netherlands (CBS) using AIMS-03-01 AI Risk Management Methodology, the evaluation of each risk, the selected treatment and controls, the residual risk and the acceptance decision. The treatment plan sets out the actions, owners, due dates and resources. Together they provide the documented results of AI risk assessment and AI risk treatment required by ISO/IEC 42001 and the basis for the Statement of Applicability (AIMS-03-03 Statement of Applicability).

# 2  Scope

The register covers AIMS-level risks and the risks of the six AI systems in the inventory (AIMS-05-06 AI System Inventory): AI-001 automated ISCO/NACE coding, AI-002 ML-based editing and imputation, AI-003 classification of web-scraped CPI data, AI-004 internal generative AI assistant, AI-005 public AI search/chat assistant and AI-006 classification of aerial and satellite images. This version (0.1) is the baseline assessment performed during AIMS implementation; ratings are provisional until validated in the impact assessments (AIMS-03-04 AI System Impact Assessment Procedure).

# 3  References

- ISO/IEC 42001:2023 clauses 6.1.2, 6.1.3, 8.2 and 8.3; Annex A controls as referenced per risk.

- ISO/IEC 23894:2023; ISO 31000:2018.

- AIMS-03-01 AI Risk Management Methodology – scales, criteria and acceptance rules used in this register.

# 4  Terms

Terms are defined in AIMS-00-02 Terms, Definitions and Abbreviations. Impact dimensions are abbreviated: D1 individuals and fundamental rights; D2 statistical quality and public trust; D3 confidentiality and security; D4 legal and regulatory; D5 operational.

# 5  Roles and responsibilities

- AI Risk and Ethics Officer maintains the register, checks consistency of ratings and reports to the AIGB each quarter.

- Risk owners (AI System Owner or the role named) keep their entries current, own the treatment actions and propose acceptance.

- AIGB accepts High residual risks and monitors Critical risks until treated.

- AIMS Manager uses the register to maintain the SoA and the AI objectives.

# 6  Risk register and treatment plan

## 6.1  Summary of the risk profile

The baseline assessment identified 25 risks: 4 are AIMS-wide and the others are linked to one or more AI systems. Before treatment, 2 are Critical, 12 High, 11 Medium and 0 Low. After the planned treatment, the expected residual profile is 0 Critical, 2 High, 19 Medium and 4 Low.

Table 6-1  Risk profile

| Rating | Inherent (number of risks) | Residual after treatment |
|---|---|---|
| Critical (20–25) | 2 | 0 |
| High (10–16) | 12 | 2 |
| Medium (5–9) | 11 | 19 |
| Low (1–4) | 0 | 4 |

The profile is dominated by statistical quality and public trust (D2) and confidentiality (D3). This reflects the CBS position: the AI systems do not make decisions about individuals, but errors or disclosures in official statistics have wide societal effects.

### 6.1.1  Highest risks

- R-014 Confidential data entered into generative AI assistant (AI-004) – inherent 4×5 = 20 Critical; residual 2×5 = 10 High.

- R-017 Public chat assistant gives wrong statistics (AI-005) – inherent 4×5 = 20 Critical; residual 2×5 = 10 High.

- R-008 Model obsolescence after classification revision (AI-001) – inherent 4×4 = 16 High; residual 2×4 = 8 Medium.

- R-012 Undetected drift in web-scraped CPI data (AI-003) – inherent 4×4 = 16 High; residual 2×4 = 8 Medium.

### 6.1.2  Decisions requested from the AIGB

- Acceptance of residual High risk R-014 (confidential data in AI-004). Even with enterprise contract terms, filtering and training, misuse by an individual cannot be fully excluded and the impact would be Severe. Proposal: accept on condition that TA-14 is completed before production use, that a 6-month review is held, and that use of AI-004 with microdata remains prohibited in AIMS-08-01.

- Go-live decision for AI-005 linked to R-017 (wrong statistics in public assistant). Proposal: no go-live until TA-17 and TA-18 are completed and evaluation results meet the threshold; the AIGB then decides on acceptance of the residual High risk.

- Monitoring of Critical risks R-014 and R-017 until their treatment is verified.

- Note the treatment plan and resources (Table 6-4) and confirm the inclusion of budget items in the planning and control cycle.

## 6.2  Inherent and residual risk maps

Numbers in the cells are risk IDs (R-0xx).

Table 6-2  Inherent risk map

| Likelihood \ Impact | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Severe |
|---|---|---|---|---|---|
| 5 Almost certain |  |  |  |  |  |
| 4 Likely |  |  | 001, 015, 016 | 008, 012 | 014, 017 |
| 3 Possible |  | 022 | 002, 004, 006, 011, 013, 021, 025 | 003, 005, 007, 009, 010, 018 |  |
| 2 Unlikely |  |  |  | 019, 020, 024 | 023 |
| 1 Rare |  |  |  |  |  |

Table 6-3  Residual risk map (after planned treatment)

| Likelihood \ Impact | 1 Negligible | 2 Minor | 3 Moderate | 4 Major | 5 Severe |
|---|---|---|---|---|---|
| 5 Almost certain |  |  |  |  |  |
| 4 Likely |  |  |  |  |  |
| 3 Possible |  |  | 016 |  |  |
| 2 Unlikely |  | 022 | 001, 002, 004, 006, 007, 010, 011, 013, 015, 021, 025 | 003, 005, 008, 009, 012, 018 | 014, 017 |
| 1 Rare |  |  |  | 019, 020, 024 | 023 |

## 6.3  How to read the register

- L, I, Score, Rating – inherent likelihood and impact (1–5) with current controls, using AIMS-03-01. The dimension(s) that determine the impact are shown in brackets.

- Treatment – Avoid, Modify, Share or Retain.

- Controls – Annex A control of ISO/IEC 42001 and the CBS document implementing it.

- Residual L/I/Score – expected after completion of the actions in Table 6-4.

- Status – Open (treatment in progress), Treated (controls verified), Accepted, or Closed.

## 6.4  AI risk register

| ID | Description | Source | AI system | Owner | L | I | Score | Rating | Treat-ment | Controls (Annex A – CBS document) | Residual L/I/Score | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-001 | Unregistered (shadow) AI use. AI systems or tools are used outside the AIMS (e.g. staff using consumer generative AI services, or teams deploying ML scripts in statistical production without registration), so their risks are never assessed. | Governance; level of automation | AIMS-wide | AIMS Manager | 4 | 3 (D2/D3) | 12 | High | Modify | A.3.2 – AIMS-02-02 A.6.2.7 – AIMS-05-06 A.9.2 – AIMS-08-01 A.4.2 – AIMS-04-01 | 2/3/6 Medium | Open – treatment in progress |
| R-002 | Insufficient AI competence and literacy. Staff, AI System Owners and managers lack the knowledge to recognise AI limitations, bias and confidentiality risks, weakening oversight and the measures CBS takes to promote AI literacy under Art. 4 of the AI Act. | Human resources; AI expertise | AIMS-wide | AIMS Manager | 3 | 3 (D2) | 9 | Medium | Modify | A.4.6 – AIMS-04-02 A.3.2 – AIMS-02-02 | 2/3/6 Medium | Open – treatment in progress |
| R-003 | Wrong AI Act role allocation. CBS misjudges whether it is provider or deployer of a system (in particular when it substantially modifies or rebrands a third-party model for AI-005, which can shift provider obligations under Art. 25), so obligations are missed. | Regulatory; value chain | AI-004, AI-005 | AI Risk and Ethics Officer | 3 | 4 (D4) | 12 | High | Modify | A.10.2 – AIMS-09-01 A.5.2 – AIMS-03-04 | 2/4/8 Medium | Open – treatment in progress |
| R-004 | Regulatory change not tracked. Changes in AI Act guidance, delegated acts or national implementation (supervisory authorities, Algorithm Register obligations) are not picked up in time, leaving AIMS documents and controls outdated. | Regulatory environment | AIMS-wide | AIMS Manager | 3 | 3 (D4) | 9 | Medium | Modify | A.2.3 – AIMS-02-01 A.2.4 – AIMS-02-01 | 2/3/6 Medium | Open – treatment in progress |
| R-005 | Impact assessments missing or outdated. An AI system is deployed, or significantly changed, without a current integrated impact assessment, so impacts on individuals and society are not considered in risk treatment. | Lifecycle; governance | AIMS-wide | AI Risk and Ethics Officer | 3 | 4 (D1/D4) | 12 | High | Modify | A.5.2 – AIMS-03-04 A.5.3 – AIMS-03-05 A.6.2.5 – AIMS-05-04 | 2/4/8 Medium | Open – treatment in progress |
| R-006 | Key-person dependency in AI Development Team. Production models are maintained by a small number of specialists; turnover or absence leads to undocumented models that cannot be retrained, validated or explained. | Human resources; maintainability | AI-001, AI-002, AI-003 | AIMS Manager | 3 | 3 (D5) | 9 | Medium | Modify | A.4.6 – AIMS-04-01 A.6.2.7 – AIMS-05-06 A.6.2.3 – AIMS-05-02 | 2/3/6 Medium | Open – treatment in progress |
| R-007 | Bias in automated ISCO/NACE coding. The classifier performs worse for answers written in non-standard Dutch, by respondents with lower language proficiency, or for small and emerging occupations and activities, causing biased distributions in published statistics. | ML: training data representativeness; fairness | AI-001 | AI System Owner | 3 | 4 (D2/D1) | 12 | High | Modify | A.7.4 – AIMS-06-02 A.6.2.4 – AIMS-05-03 A.5.4 – AIMS-03-04 A.9.2 – AIMS-08-02 | 2/3/6 Medium | Open – treatment in progress |
| R-008 | Model obsolescence after classification revision. Revisions of the classifications (e.g. NACE Rev. 2.1, future ISCO updates) and changing language use make the trained model stale, producing systematic coding errors and breaks in series. | ML: concept drift; system life cycle | AI-001 | AI System Owner | 4 | 4 (D2) | 16 | High | Modify | A.6.2.6 – AIMS-05-05 A.6.2.2 – AIMS-05-02 A.7.2 – AIMS-06-01 | 2/4/8 Medium | Open – treatment in progress |
| R-009 | Bias introduced by ML imputation. ML imputation shrinks variance and under-represents extreme or rare values, or reproduces non-response patterns, biasing estimates for small domains and distributions. | ML: model assumptions; data quality | AI-002 | AI System Owner | 3 | 4 (D2) | 12 | High | Modify | A.6.2.4 – AIMS-05-03 A.7.4 – AIMS-06-02 A.6.2.3 – AIMS-05-02 | 2/4/8 Medium | Open – treatment in progress |
| R-010 | Trend break in published series. Switching from rule-based to ML editing and imputation, or retraining a model, changes outcomes so that published series are no longer comparable over time without explanation to users. | System life cycle; CBS-specific | AI-002 (also AI-001, AI-003) | AI System Owner | 3 | 4 (D2) | 12 | High | Modify | A.6.2.5 – AIMS-05-04 A.8.5 – AIMS-07-01 A.6.2.4 – AIMS-05-03 | 2/3/6 Medium | Open – treatment in progress |
| R-011 | Insufficient explainability of edits. Edits and imputations made by gradient boosting models cannot be explained case by case to methodologists, auditors or data users, conflicting with the Code of Practice principle on sound methodology. | Lack of transparency and explainability | AI-002 | AI System Owner | 3 | 3 (D2/D4) | 9 | Medium | Modify | A.6.2.3 – AIMS-05-02 A.6.2.7 – AIMS-05-06 A.8.2 – AIMS-07-01 | 2/3/6 Medium | Open – treatment in progress |
| R-012 | Undetected drift in web-scraped CPI data. Retailers change website structures, product descriptions or assortments; classification quality drops without being noticed, leading to errors in CPI/HICP sub-indices. | Data provider (third party); ML: data drift | AI-003 | AI System Owner | 4 | 4 (D2) | 16 | High | Modify | A.6.2.6 – AIMS-05-05 A.7.5 – AIMS-06-02 A.10.3 – AIMS-09-01 | 2/4/8 Medium | Open – treatment in progress |
| R-013 | Legal or contractual challenge to web scraping. A retailer objects to scraping (terms of use, database right, server load), or blocks access, creating legal exposure and loss of a CPI data source. | Data acquisition; legal | AI-003 | AI System Owner | 3 | 3 (D4/D5) | 9 | Medium | Modify | A.7.3 – AIMS-06-01 A.10.3 – AIMS-09-01 A.10.3 – AIMS-09-02 | 2/3/6 Medium | Open – treatment in progress |
| R-014 | Confidential data entered into generative AI assistant. Staff paste confidential statistical microdata, personal data or unpublished results into prompts; the supplier stores or uses them (e.g. for training or abuse monitoring outside the EU), breaching statistical confidentiality under the CBS Act and the GDPR. | Use of AI; third-party model; CBS-specific | AI-004 | AI System Owner | 4 | 5 (D3/D4) | 20 | Critical | Modify | A.10.3 – AIMS-09-02 A.9.2 – AIMS-08-01 A.9.4 – AIMS-08-01 A.4.6 – AIMS-04-02 A.7.2 – AIMS-06-01 | 2/5/10 High | Open – residual High, AIGB acceptance required |
| R-015 | Unverified generative AI output used in production. Hallucinated text or faulty code produced by the assistant is used in statistical production, methodology notes or publications without adequate verification. | ML: generative model limitations; automation bias | AI-004 | AI System Owner | 4 | 3 (D2) | 12 | High | Modify | A.9.2 – AIMS-08-01 A.9.3 – AIMS-08-02 A.4.6 – AIMS-04-02 | 2/3/6 Medium | Open – treatment in progress |
| R-016 | Dependence on third-party LLM supplier. The supplier changes or retires the model version, changes terms or prices, processes data outside the EU, or is subject to foreign access laws; CBS cannot switch quickly (lock-in). | Third-party dependency; CBS-specific | AI-004, AI-005 | AI System Owner | 4 | 3 (D5/D3) | 12 | High | Share | A.10.3 – AIMS-09-01 A.10.3 – AIMS-09-02 A.4.4 – AIMS-04-01 | 3/3/9 Medium | Open – treatment in progress |
| R-017 | Public chat assistant gives wrong statistics. The public assistant presents incorrect figures, outdated values or misleading interpretations as CBS information (e.g. during elections or economic news), damaging trust in official statistics. | ML: generative model limitations; complexity of environment | AI-005 | AI System Owner | 4 | 5 (D2) | 20 | Critical | Modify | A.6.2.4 – AIMS-05-03 A.6.2.6 – AIMS-05-05 A.8.2 – AIMS-07-01 A.9.4 – AIMS-05-02 | 2/5/10 High | Open – residual High, AIGB decision before go-live |
| R-018 | Prompt injection and misuse of public assistant. Users manipulate the assistant (prompt injection, jailbreak) into producing partisan, offensive or non-impartial content under the CBS name, revealing system instructions or retrieving non-public content. | Security; level of automation | AI-005 | AI System Owner | 3 | 4 (D2/D3) | 12 | High | Modify | A.6.2.4 – AIMS-05-03 A.6.2.8 – AIMS-05-05 A.7.2 – AIMS-06-01 | 2/4/8 Medium | Open – treatment in progress |
| R-019 | Transparency and privacy obligations of public assistant not met. Users are not clearly told they interact with AI (AI Act Art. 50), or chat logs containing personal data are retained without a legal basis or retention limit. | Regulatory; privacy | AI-005 | AI System Owner | 2 | 4 (D4/D1) | 8 | Medium | Modify | A.8.2 – AIMS-07-01 A.8.5 – AIMS-07-01 A.5.4 – AIMS-03-04 | 1/4/4 Low | Open – to be closed before go-live |
| R-020 | Disclosure through high-resolution land-use outputs. Detailed land-use classification of aerial images, combined with other data, reveals information about identifiable persons, farms or businesses. | Privacy; CBS-specific (disclosure) | AI-006 | AI System Owner | 2 | 4 (D3/D1) | 8 | Medium | Modify | A.5.4 – AIMS-03-04 A.7.2 – AIMS-06-01 | 1/4/4 Low | Open – treatment in progress |
| R-021 | Premature use of experimental model. Results of the experimental image classifier are used in official land-use statistics before validation is complete. | Technology readiness; life cycle | AI-006 | AI System Owner | 3 | 3 (D2) | 9 | Medium | Modify | A.6.1.3 – AIMS-05-01 A.6.2.4 – AIMS-05-03 | 2/3/6 Medium | Open – treatment in progress |
| R-022 | Unmanaged environmental footprint. Energy use of deep learning training (AI-006) and of LLM usage (AI-004, AI-005) is not measured or considered, conflicting with CBS sustainability commitments. | Environmental impact | AI-004, AI-005, AI-006 | AIMS Manager | 3 | 2 (D5) | 6 | Medium | Modify | A.5.5 – AIMS-03-04 A.4.5 – AIMS-04-01 | 2/2/4 Low | Open – treatment in progress |
| R-023 | Disclosure of microdata through trained models. Models trained on confidential microdata or free text (AI-001, AI-002) memorise identifying details (names, employers, rare values) that can be extracted if models or embeddings are shared or exposed. | Privacy; security; CBS-specific (disclosure) | AI-001, AI-002 | AI System Owner | 2 | 5 (D3) | 10 | High | Modify | A.7.6 – AIMS-06-01 A.6.2.5 – AIMS-05-04 A.4.4 – AIMS-04-01 | 1/5/5 Medium | Open – treatment in progress |
| R-024 | Compromised ML supply chain. Malicious or vulnerable open-source packages, pre-trained models or container images enter the ML pipeline, enabling manipulation of outputs or data exfiltration. | Security; system hardware/software issues | AI-001, AI-002, AI-003, AI-006 | CISO | 2 | 4 (D3) | 8 | Medium | Modify | A.4.4 – AIMS-04-01 A.6.2.5 – AIMS-05-04 A.7.5 – AIMS-06-02 | 1/4/4 Low | Open – treatment in progress |
| R-025 | Automation bias in human review. Coders and analysts accept ML suggestions without real scrutiny because of workload or trust in the model, so human oversight becomes ineffective. | Level of automation; human factors | AI-001, AI-002 | AI System Owner | 3 | 3 (D2) | 9 | Medium | Modify | A.9.2 – AIMS-08-02 A.4.6 – AIMS-04-02 | 2/3/6 Medium | Open – treatment in progress |

## 6.5  Treatment plan

Due dates are relative to the start of AIMS implementation (year 1 = first year after approval of the AI Policy). Resources marked [€ x] are to be estimated by the AIMS Manager.

Table 6-4  Treatment plan

| Action | Risk(s) | Action description | Action owner | Due | Resources | Acceptance decision for residual risk |
|---|---|---|---|---|---|---|
| TA-01 | R-001 | Run an AI discovery survey across all divisions and register every AI system and AI tool in AIMS-05-06; block unapproved consumer AI services at the network proxy. | AIMS Manager; CISO | Q1 year 1 | 0.3 FTE for 3 months; CISO network team | Medium – AI System Owner role (AIMS Manager) + AI Risk and Ethics Officer |
| TA-02 | R-001, R-015 | Publish the AIMS-08-01 AI Acceptable Use Policy and require acknowledgement by all AI-004 users. | AIMS Manager | Q1 year 1 | Communications support | Covered by TA-01 |
| TA-03 | R-002, R-025, R-015 | Roll out the role-based AI literacy programme (AIMS-04-02): basic module for all staff, advanced modules for AI System Owners, AI Development Team and reviewers. | AIMS Manager | Q4 year 1 | [€ x] training budget; HR learning platform | Medium – AIMS Manager + AI Risk and Ethics Officer |
| TA-04 | R-003 | Document the AI Act role per system and per supplier in AIMS-05-06; legal review of AI-005 integration design for possible provider role (Art. 25). | AI Risk and Ethics Officer; [Legal Affairs] | Q2 year 1 | [Legal Affairs] 10 days | Medium – AI System Owner (AI-005) + AI Risk and Ethics Officer |
| TA-05 | R-004 | Set up regulatory horizon scanning with quarterly update of AIMS-12-01; subscribe to AI Office, AP and Algoritmekader updates. | AIMS Manager | Q2 year 1 | 2 days per quarter | Medium – AIMS Manager + AI Risk and Ethics Officer |
| TA-06 | R-005 | Complete integrated impact assessments for AI-001 to AI-004; make impact assessment a mandatory stage-gate criterion in AIMS-05-01 and AIMS-05-04. | AI Risk and Ethics Officer | Q3 year 1 | 15 days per system (assessment team) | Medium – AI Risk and Ethics Officer + AI System Owners |
| TA-07 | R-006 | Create model cards and runbooks for AI-001 to AI-003; ensure at least two trained maintainers per production model. | AI System Owners | Q3 year 1 | 20 days AI Development Team | Medium – AI System Owners + AI Risk and Ethics Officer |
| TA-08 | R-007 | Add subgroup performance tests (by sector, education level, answer length, language features) to V&V; route low-confidence and under-performing segments to manual coding. | AI System Owner (AI-001) | Q2 year 1 | 15 days AI Development Team; Head of Methodology review | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-09 | R-008 | Retrain AI-001 for NACE Rev. 2.1 with newly coded training data; implement monthly drift monitoring and an annual retraining review. | AI System Owner (AI-001) | Q2 year 1 | 30 days coding staff for training data; 15 days AI Development Team | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-10 | R-009, R-011 | Independent validation of AI-002 by Head of Methodology: bias and variance checks against rule-based method; produce methodology documentation and explainability summaries (feature importance per edit type). | Head of Methodology; AI System Owner (AI-002) | Q3 year 1 | 25 days methodology staff | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-11 | R-010 | Require parallel runs and bridging tables for any method change or retraining affecting published series; announce changes in release notes per AIMS-07-01. | AI System Owners (AI-001–AI-003) | Q2 year 1 | Included in release planning | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-12 | R-012 | Implement automated scraper health checks and classification drift dashboards for AI-003; monthly manual sample review of [n] products per COICOP group. | AI System Owner (AI-003) | Q2 year 1 | 10 days AI Development Team; price statistics staff | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-13 | R-013 | Apply ESS web-scraping principles: identify CBS in user agent, respect robots.txt and rate limits, notify retailers, and seek data-sharing agreements with major retailers. | AI System Owner (AI-003); Procurement | Q3 year 1 | [Legal Affairs] 5 days | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-14 | R-014 | Contract AI-004 under enterprise terms: no training on CBS data, zero or minimal retention, EU processing, audit rights (AIMS-09-02); deploy prompt filtering for personal and confidential data; technical block on uploads of microdata files. | AI System Owner (AI-004); CISO; Procurement | Before production use (Q2 year 1) | Licence cost [€ x]; DLP configuration | High – AIGB acceptance of residual risk required |
| TA-15 | R-015 | Require human review and labelling of AI-assisted content in publications and code reviews for AI-generated code in production pipelines. | AI System Owner (AI-004) | Q2 year 1 | None beyond TA-03 | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-16 | R-016 | Include model change notification, version pinning, exit and data-return clauses; keep an abstraction layer to allow switching between EU-hosted or open-weight models. | Procurement; AI System Owner (AI-004/AI-005) | Q3 year 1 | 10 days AI Development Team | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-17 | R-017 | Design AI-005 so that figures are retrieved from StatLine through the API and cited with table link and date, never generated; evaluation set of [500] questions with ≥ [98] % figure accuracy before go-live; out-of-scope refusal; human-reviewed answer sampling after launch. | AI System Owner (AI-005) | Before go-live | 0.5 FTE AI Development Team for 6 months | High – AIGB decision required before go-live |
| TA-18 | R-018 | Red-team testing for prompt injection and political neutrality; restrict retrieval index to published content; logging and abuse monitoring per AIMS-05-05. | AI System Owner (AI-005); CISO | Before go-live | External red-team [€ x] | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-19 | R-019 | AI disclosure notice in interface; privacy notice and chat-log retention of [30] days; DPIA module in the integrated impact assessment. | AI System Owner (AI-005); DPO | Before go-live | Communications; DPO 5 days | Low – AI System Owner |
| TA-20 | R-020, R-023 | Apply statistical disclosure control to AI-006 outputs (minimum cell sizes, aggregation grid); prohibit sharing of models trained on microdata outside CBS secure environment; test models for memorisation. | AI System Owners (AI-001, AI-002, AI-006); DPO | Q3 year 1 | 10 days methodology staff | Low/Medium – per risk |
| TA-21 | R-021 | Keep AI-006 in experimental status until stage-gate validation against reference data is approved by Head of Methodology. | AI System Owner (AI-006) | Ongoing | None | Medium – AI System Owner + AI Risk and Ethics Officer |
| TA-22 | R-022 | Measure energy use of training runs and estimated LLM usage; include environmental criteria in design choices and supplier selection. | AIMS Manager | Q4 year 1 | 3 days | Low – AIMS Manager |
| TA-23 | R-024 | Use approved package mirror, dependency scanning and signed model artefacts in the ML pipeline; align with BIO2 secure development measures. | CISO | Q3 year 1 | Security team 10 days | Low – AIMS Manager (as owner of AIMS-level risk) [confirm CISO as owner] |

## 6.6  Opportunities

Table 6-5  AI opportunities

| ID | Opportunity | AI system | Expected benefit | Owner | Action to realise | Related AI objective (AIMS-03-06) |
|---|---|---|---|---|---|---|
| O-01 | Extend automated ISCO/NACE coding to further surveys and registers, reducing manual coding effort and speeding up releases. | AI-001 | Operational efficiency; timeliness | AI System Owner | Business case and impact screening for [two] additional surveys; reuse V&V evidence. | OBJ-04 |
| O-02 | Make StatLine accessible to non-expert users through a conversational interface, increasing the reach and use of official statistics. | AI-005 | Public value; trust; accessibility | AI System Owner | Pilot with user panel; measure answer accuracy and user satisfaction before go-live. | OBJ-02, OBJ-06 |
| O-03 | Use ML editing to reduce re-contacts of businesses and households, lowering response burden. | AI-002 | Response burden; cost | AI System Owner | Measure re-contact rate before and after ML editing; report in quality report. | OBJ-04 |
| O-04 | Produce land-use statistics at higher spatial and temporal resolution at lower cost. | AI-006 | New statistical output | AI System Owner | Complete validation against reference survey; decide on production status at stage gate. | OBJ-04 |
| O-05 | Reuse AIMS documentation for the Dutch Algorithm Register, ESS cooperation and external accountability, strengthening CBS as a reference for trustworthy AI in official statistics. | AIMS-wide | Reputation; efficiency of accountability | AIMS Manager | Publish register entries from inventory data; share methodology with ESS partners. | OBJ-06 |

# 7  Records

This register is a controlled record under AIMS-04-04 Control of Documented Information. Previous versions, acceptance decisions (AIGB minutes) and evidence of completed actions are retained for the life of the AIMS plus [7] years [verify with CBS selection list]. The register is classified CBS Internal; summaries may be shared with the Central Commission for Statistics (CCS) and auditors.

# 8  Related documents

AIMS-03-01 AI Risk Management Methodology; AIMS-03-03 Statement of Applicability; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-03-05 AI System Impact Assessment Template; AIMS-03-06 AI Objectives and Change Planning; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory; AIMS-09-01 AI Supplier and Customer Management Procedure; AIMS-09-02 AI Procurement Requirements Checklist; AIMS-10-01 AIMS Monitoring and KPI Framework; AIMS-10-03 Management Review Procedure.

## Open items

- Ratings are provisional and must be confirmed in the integrated impact assessments for each system.

- Budget figures [€ x] and FTE estimates to be completed by the AIMS Manager.

- Existence and name of a [Legal Affairs] unit at CBS to be confirmed.

- Owner of R-024 (CISO is not an AIMS risk-owner role in all documents) to be confirmed by the AIGB.

- Number of AI-004 users and current contract terms of the LLM supplier to be confirmed.
