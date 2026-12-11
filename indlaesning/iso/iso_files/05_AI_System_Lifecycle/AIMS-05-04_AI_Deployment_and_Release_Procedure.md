Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-04

AI Deployment and Release Procedure

| Title | AI Deployment and Release Procedure |
|---|---|
| Document ID | AIMS-05-04 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A control A.6.2.5 (supports clause 8.1) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose and scope

This procedure governs how an AI system, or a new version of it, is released into production at CBS. It implements A.6.2.5 (AI system deployment) and provides the evidence for gate G5 of AIMS-05-01 AI System Lifecycle Procedure. It covers first releases, retraining, configuration changes and supplier model updates for AI-001 to AI-005, and the transfer of AI-006 to production should that be decided. Because AI outputs feed official statistics, the procedure gives particular attention to parallel runs and trend breaks in published series.

# References and terms

ISO/IEC 42001:2023 A.6.2.5 and clause 8.1; European Statistics Code of Practice (coherence and comparability, accessibility and clarity); CBS revision and release policy [confirm document name]; Regulation (EU) 2016/792 on harmonised indices of consumer prices for changes affecting the HICP [verify notification requirements]. Terms are defined in AIMS-00-02 Terms, Definitions and Abbreviations. A trend break is a change in a published series caused by a change in method rather than by real-world developments.

# Roles and responsibilities

| Role | Responsibilities |
|---|---|
| AI System Owner | Requests the release, completes the readiness checklist with the team, signs the release decision, owns user communication. |
| AI Development Team | Prepares the release package, deployment scripts, rollback plan and monitoring configuration; executes deployment. |
| Head of Methodology | Confirms G4 result, approves parallel-run design and trend-break treatment, approves methodological notes. |
| AIGB | Approves impact assessments and High residual risks before first release and before significant changes. |
| CISO / DPO | Security sign-off; confirmation that privacy measures from the DPIA are implemented. |
| Communications | Publishes methodological notes, release-calendar notices and public information for AI-005 (AIMS-07-01 AI Transparency Procedure). |
| AIMS Manager | Updates AIMS-05-06 AI System Inventory and checks completeness of release records. |

# Procedure

## Classification of changes

Model updates and retraining are changes and are never deployed without classification. The AI Development Team proposes a class; the AI System Owner confirms it, and in case of doubt the higher class applies.

| Class | Examples | Required route |
|---|---|---|
| Minor | Bug fix without effect on outputs; infrastructure patch; update of monitoring dashboards. | Verification by AI Development Team; release by AI System Owner; record in change log. |
| Standard | Scheduled retraining on new data with unchanged features, architecture and thresholds, where outputs stay within the tolerance agreed at G4; refresh of AI-005 retrieval index with new StatLine tables. | Automated regression tests plus check against the validation tolerances by the validation team; release by AI System Owner. |
| Significant | New model type or features; changed thresholds or level of automation; new data source; new classification version; new supplier model version for AI-004/AI-005; change of intended purpose or user group; outputs outside G4 tolerance. | Re-enter lifecycle at stage 2 or 3; new G4 (AIMS-05-03) and G5 including impact assessment update and risk acceptance. |

Suppliers of AI-004 and AI-005 must announce model version changes in advance (AIMS-09-02 AI Procurement Requirements Checklist). Where the supplier's API allows, CBS pins the model version so that changes happen only through this procedure.

## Release readiness checklist

| # | Check | Evidence |
|---|---|---|
| 1 | G4 passed; conditions from the validation report closed or accepted. | Validation report |
| 2 | Impact assessment completed and approved by the AIGB; DPIA completed where required. | AIMS-03-05; DPIA |
| 3 | Residual risks accepted at the right level (AIMS-03-01 AI Risk Management Methodology). | AIMS-03-02 entries |
| 4 | Parallel-run results available and trend-break treatment agreed (section 4.4). | Parallel-run report |
| 5 | Rollback plan written and tested in the acceptance environment. | Test log |
| 6 | Monitoring metrics, thresholds and alerts configured; drift baselines loaded (AIMS-05-05). | Monitoring plan |
| 7 | Event logging active and access restricted. | Log configuration |
| 8 | Human oversight in place: reviewers trained, queues and override function working (AIMS-08-02). | Training records |
| 9 | Security tests passed and CISO sign-off. | Security report |
| 10 | Transparency information, methodological note and Algorithm Register entry prepared. | Drafts approved |
| 11 | Technical documentation (AIMS-05-02 Part G) and inventory updated. | Document versions |
| 12 | Users and production teams informed of go-live date and fallback contacts. | Communication log |

## Approvals and rollback

The AI System Owner signs the release decision once the checklist is complete. For first releases and significant changes, the AIGB decision on the impact assessment and on any High residual risk must be recorded before signature. Each release has a rollback plan that names the previous model version or the non-AI fallback method (e.g. full manual coding for AI-001, rule-based editing for AI-002, the previous classification model for AI-003, switching off AI-005 and showing the standard search), the trigger for rollback (S1/S2 incident, threshold breach defined in AIMS-05-05), the person role authorised to trigger it (AI System Owner, or the on-duty production lead in urgent cases) and the time needed. Rollback must be possible before the next publication deadline.

## Parallel runs and trend breaks

When an AI method replaces an existing method for a published statistic, both methods run in parallel before the switch:

- Duration: at least [two] full production cycles, and for monthly CPI-related changes (AI-003) at least [three to six] months; for annual statistics, at least one reference year re-estimated with both methods.

- Comparison: differences in levels, growth rates and breakdowns are quantified for every published cell and assessed against sampling error and the materiality thresholds of AIMS-05-03.

- Decision on the break: if differences are not material, the switch is documented in the methodological description. If material, the Head of Methodology decides on treatment: back-casting of the series, publication of a bridge table or both series for an overlap period, or a marked break with explanation.

- Communication: a methodological note is published with or before the first release under the new method, explaining the change, its size and its treatment, in line with AIMS-07-01 AI Transparency Procedure and the CBS revision policy. Breaks are announced in advance where the release calendar allows.

- European statistics: where the series is transmitted to Eurostat (e.g. HICP for AI-003, labour force statistics for AI-001), the Eurostat contact unit is informed of the methodological change according to the applicable regulation [verify notification duties].

## Communication

| Release type | Audience and message | Channel | Responsible (role) |
|---|---|---|---|
| Any release | Production teams, coders, analysts: go-live date, changes in workflow, fallback contacts. | Internal notice, team briefing | AI System Owner |
| Significant change affecting published series | Users of the statistic: what changes, size of trend break, treatment, date. | Methodological note, release calendar, StatLine table notes | Communications with Head of Methodology |
| ESS-relevant change | Eurostat and, where relevant, other ESS partners. | Formal notification [verify] | AI System Owner |
| First release or major change of AI-005 | Public: that an AI assistant is used, its limits, how answers are sourced, how to give feedback. | Website, Algorithm Register, in-tool notice | Communications (AIMS-07-01) |
| AI-004 changes | Staff in the pilot: new functions, rules of use, model version. | Intranet | AI System Owner |

## After go-live

During the first [three] production cycles after a release, monitoring runs at increased frequency and the validation team reviews the results. The AIMS Manager updates the inventory (stage, version, last review). The release record is closed when the hypercare period ends without S1 or S2 incidents.

# Records

Release request and classification, readiness checklist, approvals, parallel-run report, trend-break decision, methodological note, rollback test log and change log are kept as controlled records under AIMS-04-04 Control of Documented Information for the life of the system plus [10] years.

# Related documents

AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-02 AI Requirements and Design Template; AIMS-05-03 AI Verification and Validation Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-05-06 AI System Inventory; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-03-04 AI System Impact Assessment Procedure; AIMS-07-01 AI Transparency Procedure; AIMS-08-02 Human Oversight Procedure; AIMS-09-01 AI Supplier and Customer Management Procedure.

# Open items

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-04-1 | Confirm name and content of the CBS revision and release policy. | Head of Methodology |
| OI-05-04-2 | Set parallel-run durations per statistic. | Head of Methodology with AI System Owners |
| OI-05-04-3 | Verify Eurostat notification duties for HICP and LFS method changes. | AI System Owners AI-001, AI-003 |
