Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

Nonconformity and Corrective Action Procedure

| Document ID | AIMS-11-01 |
|---|---|
| Title | Nonconformity and Corrective Action Procedure |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Clause 10.2 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

This procedure describes how CBS identifies nonconformities in its AI Management System and AI systems, reacts to them, finds and removes their causes, and checks that the actions worked. The aim is to prevent the same problem from happening again, not to find someone to blame.

# 2  Scope

It applies to nonconformities against ISO/IEC 42001, AIMS documents, legal requirements on AI and the requirements set for individual AI systems (AI-001 to AI-006). Incidents are handled first under AIMS-05-05 AI Operation, Monitoring and Incident Procedure; when an incident reveals a failure to meet a requirement, a nonconformity is raised under this procedure. Nonconformities in the information security or privacy management systems follow their own procedures but are linked where AI is involved.

# 3  References

- ISO/IEC 42001:2023 clause 10.2 (nonconformity and corrective action); also 9.2 (internal audit) and 9.3 (management review) as sources.

- ISO 31000 and AIMS-03-01 AI Risk Management Methodology for assessing the consequences of a nonconformity.

# 4  Terms

- Nonconformity (NC) – a requirement that is not met. Major NC – absence or total breakdown of a required process, or a failure that creates a High or Critical risk. Minor NC – an isolated lapse that does not undermine the process.

- Observation – not a nonconformity, but a weakness that could become one; handled as an improvement in AIMS-11-02 Continual Improvement Register.

- Correction – action to remove the immediate nonconformity. Corrective action – action to remove its cause so it does not recur.

- Other terms: see AIMS-00-02 Terms, Definitions and Abbreviations.

# 5  Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Anyone | Reports possible nonconformities to the AIMS Manager or through the concern route (AIMS-02-04). |
| AIMS Manager | Registers and classifies NCs; assigns an action owner; tracks deadlines; verifies closure; reports to management review. |
| Action owner (usually the AI System Owner or process owner) | Leads correction, root cause analysis and corrective action; reports progress. |
| AI Risk and Ethics Officer | Supports root cause analysis for major NCs; assesses risk consequences. |
| Internal Audit function | Raises audit NCs; verifies effectiveness of corrective actions for audit findings. |
| AIGB | Is informed of all major NCs; approves extensions of deadlines for major NCs. |

# 6  Procedure

## 6.1  Sources of nonconformities

| Source | Examples at CBS |
|---|---|
| Internal and external audits (AIMS-10-02) | Impact assessment for AI-003 not updated after a model change; training records missing for AI-004 users. |
| AI incidents (AIMS-05-05) | AI-001 coded a batch with an outdated model because the release procedure was skipped. |
| Concerns reported by staff or public (AIMS-02-04, AIMS-07-02) | Staff report that confidential microdata was pasted into a non-approved tool. |
| Monitoring and KPIs (AIMS-10-01, AIMS-08-02) | Blind-sample agreement for AI-001 below target for two waves without action. |
| Management review (AIMS-10-03) | Objectives in AIMS-03-06 not met and no plan in place. |
| Supplier reviews (AIMS-09-01) | LLM supplier changed model version without the agreed notice. |
| Regulatory checks (AIMS-12-01) | New Art. 50 requirement not yet reflected in the AI-005 design. |

## 6.2  Process steps

| # | Step | What happens |
|---|---|---|
| 1 | Identify and record | The NC is entered in the NC register (ID NC-[year]-[nnn]) with source, requirement not met, evidence, AI system affected and date. Target: within [5 working days] of discovery. |
| 2 | React and correct | The action owner takes immediate action to control the situation and limit consequences, for example rolling back a model, restricting access, correcting a published figure (with AIMS-07-02). Corrections are recorded. |
| 3 | Classify and evaluate | The AIMS Manager classifies the NC as major or minor and checks whether similar NCs exist or could occur elsewhere (for example in other AI systems). Risk consequences are assessed with the shared risk scale and recorded in AIMS-03-02 where relevant. |
| 4 | Analyse root cause | For all major NCs and for repeated minor NCs a structured root cause analysis is done (5 whys or fishbone, see 6.3). Simple minor NCs may record a short cause statement. |
| 5 | Plan corrective action | Actions address the root cause, have an owner and a deadline and are proportionate to the effect of the NC. The plan states how effectiveness will be checked. |
| 6 | Implement | Actions are carried out; changes to AIMS documents follow AIMS-04-04 and changes to AI systems follow AIMS-05-01. |
| 7 | Review effectiveness | After an agreed period (normally [3 months]) the AIMS Manager, or Internal Audit for audit NCs, checks with evidence that the NC has not recurred and the cause is removed. |
| 8 | Close and learn | The NC is closed when effective. Risks, objectives and documents are updated if needed; lessons are shared (AIMS-04-03). |

## 6.3  Root cause analysis

5 whys – keep asking why until a cause is found that CBS can change. Example for AI-001:

| Problem | A survey wave was coded with an outdated AI-001 model version. |
|---|---|
| Why 1 | The batch job pointed to the old model file. |
| Why 2 | The new model was copied manually instead of through the release pipeline. |
| Why 3 | The pipeline did not yet support AI-001, so a manual workaround was used. |
| Why 4 | Migration of AI-001 to the pipeline was not planned or resourced. |
| Root cause | Resource planning did not cover MLOps migration (AIMS-04-01). Corrective action: plan and fund migration; until then, a four-eyes check on manual releases. |

Fishbone (Ishikawa) – for complex NCs, list possible causes under six CBS headings, then test the most likely ones: Data (quality, labels, drift), Model (design, validation, thresholds), People (competence, workload, awareness), Process (procedure missing, unclear or not followed), Technology and suppliers (tools, infrastructure, supplier changes), Governance (roles, decisions, resources).

## 6.4  Timelines and escalation

| Classification | Correction | Corrective action plan | Escalation |
|---|---|---|---|
| Major NC | Immediately | Within [10 working days] | AIGB informed at once; overdue actions to AIGB |
| Minor NC | Within [10 working days] | Within [20 working days] | Overdue actions to AIMS Manager, then AIGB |
| Observation | n/a | Handled in AIMS-11-02 | n/a |

# 7  Records

The NC register holds, for each NC: the nature of the nonconformity, the correction, the root cause, the corrective actions taken, and the result of the effectiveness review. These records are evidence for clause 10.2 and are kept for [10 years] (AIMS-04-04 Control of Documented Information). Open and overdue NCs and trends are reported to management review (AIMS-10-03 Management Review Procedure).

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-05-05 | AI Operation, Monitoring and Incident Procedure | Incidents as source |
| AIMS-10-02 | Internal Audit Procedure and Programme | Audit findings |
| AIMS-10-03 | Management Review Procedure | Review of NC trends |
| AIMS-11-02 | Continual Improvement Register | Observations and improvements |
| AIMS-03-02 | AI Risk Register and Treatment Plan | Risk update after NC |
| AIMS-02-04 | AI Concern Reporting Procedure | Concerns as source |

# Annex – Nonconformity and corrective action form

| NC ID / date raised | NC-[year]-[nnn] / [date] |
|---|---|
| Raised by (role) and source | [audit / incident / concern / monitoring / review / supplier / regulatory] |
| AI system(s) and process affected | [AI-00x; process] |
| Requirement not met | [clause, control, document section or legal provision] |
| Description and evidence |  |
| Classification | [Major / Minor]   Risk score (L × I): [ ] |
| Correction taken and date |  |
| Root cause (method used) | [5 whys / fishbone] |
| Corrective action(s), owner, deadline |  |
| Similar NCs elsewhere checked? | [yes / no – details] |
| Documents, risks or objectives updated |  |
| Effectiveness check: method, date, result |  |
| Closed by (role) and date |  |
