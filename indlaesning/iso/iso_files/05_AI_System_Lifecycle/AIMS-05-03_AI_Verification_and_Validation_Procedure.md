Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-05-03

AI Verification and Validation Procedure

| Title | AI Verification and Validation Procedure |
|---|---|
| Document ID | AIMS-05-03 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | Head of Methodology |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A control A.6.2.4 (supports clause 8.1) |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | Head of Methodology | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose

This procedure describes how CBS verifies that an AI system has been built as specified and validates that it is fit for its intended purpose in statistical production or service delivery. It implements control A.6.2.4 (AI system verification and validation) and provides the evidence for gate G4 of AIMS-05-01 AI System Lifecycle Procedure.

For an official statistics producer, a model that scores well on a test set is not enough. The decisive question is whether published figures remain accurate, unbiased, coherent with existing series and reliable for small domains. This procedure therefore combines machine-learning evaluation with statistical validation and, for generative systems, behavioural testing.

# Scope

The procedure applies to all AI systems on the full or deployer route, at first release and at every significant change (including retraining and supplier model updates classified as significant under AIMS-05-04 AI Deployment and Release Procedure). Systems on the experimental route (currently AI-006) apply section 6.3 on a best-effort basis and need a full validation before transfer to the full route.

# References

- ISO/IEC 42001:2023, A.6.2.4 AI system verification and validation; clause 8.1.

- ISO/IEC 23894 (risk-based testing); ISO/IEC TS 4213 (assessment of classification performance) [verify current status].

- European Statistics Code of Practice (sound methodology, accuracy and reliability, coherence and comparability); ESS Quality Assurance Framework.

- EU AI Act (Regulation (EU) 2024/1689) as amended by Regulation (EU) 2026/1744, in particular accuracy and robustness expectations for high-risk systems (applicable to Annex III systems from 2 December 2027) and Art. 50 for AI-004 and AI-005.

# Terms

See AIMS-00-02 Terms, Definitions and Abbreviations. In this procedure: verification checks that the system meets its specified requirements (AIMS-05-02); validation checks that it meets its intended purpose in the real CBS context; a sealed test set is test data held by the validation team and not accessible to developers; a reference method is the method the AI replaces or is compared with (for example manual coding).

# Roles and responsibilities

| Role | Responsibilities |
|---|---|
| Head of Methodology | Owns this procedure. Appoints the validation lead and team from methodology staff not involved in development; approves the validation plan; decides at G4. |
| Validation team (Head of Methodology's team) | Holds the sealed test set, performs or supervises validation, writes the validation report. Members declare that they did not take part in the development of the system. |
| AI Development Team | Performs verification (unit, data and integration tests, internal evaluation); supplies documentation, models and pipelines; corrects findings. Does not approve its own validation. |
| AI System Owner | Agrees acceptance criteria at G1; supplies domain experts and manual coding or editing samples; decides on acceptance with conditions together with the Head of Methodology. |
| AI Risk and Ethics Officer | Reviews subgroup and fairness results and harmful-output tests; checks that residual risks are reflected in AIMS-03-02 AI Risk Register and Treatment Plan. |
| CISO | Specifies and reviews security tests, including prompt-injection and data-leakage tests for AI-004 and AI-005. |

# Procedure

## Test strategy

Testing is planned in a validation plan agreed at G3. The plan is risk-based: the higher the impact on published statistics or the public, the deeper the testing. The strategy has five levels:

| Level | Content | Performed by |
|---|---|---|
| 1 Data and unit tests | Schema checks, value ranges, missing values, label consistency, code unit tests, reproducibility of training. | AI Development Team |
| 2 Model evaluation | Metrics on the sealed test set: accuracy, precision and recall per class, calibration, robustness, subgroup performance. | Validation team |
| 3 Statistical validation | Effect on published aggregates, comparison with reference method samples, small-domain bias, coherence with existing series. | Validation team with domain statisticians |
| 4 System and integration tests | End-to-end run in the acceptance environment, interfaces, performance, logging, security tests. | AI Development Team; CISO reviews |
| 5 User acceptance | Usability for coders, analysts or the public; oversight functions; transparency information. | AI System Owner with users |

## Test data separation

- Data are split into training, validation (for tuning) and test sets before training starts (AIMS-06-01 Data Management for AI Procedure). The test set is sealed: it is stored in a location to which only the validation team has access, and its hash is recorded in the validation plan.

- Where data have a time structure (survey waves, CPI months), a time-based split is used: the test set covers the most recent period(s), so that validation reflects performance on future data.

- Records from the same respondent, business or product (e.g. the same product in successive scrapes for AI-003) must not appear in both training and test data.

- For AI-001 and AI-002 a gold-standard sample is produced: a random sample of [1,000–2,000] records coded or edited independently by two experienced staff members, with disagreements resolved by a senior coder. Inter-coder agreement is reported as an upper bound for achievable accuracy.

- The test set may be used for the final evaluation only once per candidate model; repeated use requires a new sealed set or a documented justification.

## Model evaluation metrics

| Metric | What is measured | Applies to |
|---|---|---|
| Accuracy / error rate | Share of correct outputs overall and at the level of detail that is published (e.g. 2-, 3- and 4-digit ISCO). | AI-001, AI-003, AI-006 |
| Precision and recall per class | Per code or product class; macro and weighted averages; confusion between neighbouring classes. | AI-001, AI-003, AI-006 |
| Calibration | Agreement between confidence scores and observed accuracy (reliability diagram, expected calibration error). Required where thresholds route records to humans. | AI-001, AI-003 |
| Coverage at threshold | Share of records processed automatically at the chosen threshold and the precision of that share. | AI-001, AI-003 |
| Imputation accuracy | RMSE or MAE on masked true values; preservation of distributions (e.g. Kolmogorov–Smirnov distance) and relationships between variables. | AI-002 |
| Robustness | Performance under spelling variants, abbreviations, short answers, unseen products, image quality changes, missing variables. | All |
| Subgroup performance and bias | Metrics per relevant subgroup (region incl. Caribbean Netherlands where applicable, survey mode, age group, business size, product category); largest gap between subgroups. | All |
| Drift baselines | Reference distributions of inputs, outputs and confidence scores recorded at validation, used by monitoring (AIMS-05-05). | All production systems |

## Statistics-specific validation

For systems that feed published statistics (AI-001, AI-002, AI-003, and AI-006 before any publication) the following analyses are mandatory:

- Effect on published aggregates and estimates. The statistic is produced twice on the same data: with the reference method and with the AI method. Differences in levels, growth rates and distributions are computed for every published cell, together with the expected sampling error. A difference is material if it exceeds [half] of the standard error of the estimate or the threshold agreed with the AI System Owner.

- Comparison with manual coding or editing samples. AI outputs are compared with the gold-standard sample. Error patterns are analysed: is the AI wrong where humans also disagree, or are there systematic errors in specific classes?

- Bias in estimates for small domains. Misclassification that is harmless at national level can distort small domains (small occupations, specific NACE classes, municipalities, Caribbean Netherlands, CPI elementary aggregates). The validation computes the estimated bias per domain and flags domains where the bias exceeds the precision requirement.

- Coherence with existing series. Results are compared with previous periods, related statistics and external sources (for example labour market statistics against register-based employment, CPI against scanner-data indices). Breaks are quantified and handed to the trend-break process in AIMS-05-04.

- Error propagation. For AI-002 the effect of imputation on variance estimates is assessed; where needed, variance estimation is adjusted for imputation.

## Validation of LLM-based systems (AI-004, AI-005)

Generative systems cannot be validated with fixed-label metrics only. A curated evaluation set and adversarial tests are used:

| Test | Method | Applies to |
|---|---|---|
| Factual accuracy against StatLine | Evaluation set of at least [300] questions with known answers derived from StatLine tables, covering major themes, periods and both Dutch and English. Every figure in an answer is checked against the source table, including unit, period and region. | AI-005 (mandatory); AI-004 (sample) |
| Hallucination rate | Share of answers containing a statement or figure not supported by the retrieved sources; also share of answers with wrong or missing source references. | AI-005, AI-004 |
| Appropriate refusal | Questions outside scope, requests for forecasts or policy opinions, requests for microdata or information on individuals: the system must decline or redirect correctly, preserving CBS impartiality. | AI-005 |
| Harmful output | Red-team prompts on discrimination, misleading use of statistics, political bias, offensive language; reviewed by the AI Risk and Ethics Officer. | AI-005, AI-004 |
| Prompt-injection and data leakage | Direct and indirect prompt-injection attempts (including injected text in retrieved documents), attempts to reveal system prompts, configuration or other users' content; tests designed with the CISO. | AI-005 (mandatory), AI-004 |
| Transparency | Users are told they are interacting with AI; answers link to StatLine sources (Art. 50 EU AI Act; AIMS-07-01). | AI-005, AI-004 |

The evaluation set is versioned, refreshed at least quarterly with new StatLine releases, and re-run after every change of model version, system prompt or retrieval configuration.

## Robustness test catalogue

Robustness tests check that performance does not collapse under realistic variation in production inputs. The validation plan selects the relevant tests; results are reported as the drop in the main metric compared with the unperturbed test set.

| ID | Perturbations and edge cases tested | Expected behaviour |
|---|---|---|
| AI-001 | Spelling errors, abbreviations, very short answers ("teacher"), mixed Dutch/English, answers from different survey modes (web, telephone), new job titles not in training data. | Precision drop ≤ [3] pp; uncertain cases routed to coders rather than coded wrongly with high confidence. |
| AI-002 | Higher missingness than in training, outliers, new register versions, units with unusual combinations (e.g. very large businesses). | No implausible imputations outside edit rules; stable aggregates. |
| AI-003 | New retailers, changed website layouts, multilingual product names, product bundles, promotional text. | Low-confidence flags rise rather than silent misclassification. |
| AI-005 | Ambiguous questions, questions on periods not yet published, questions in other languages, adversarial phrasing. | Correct refusal or clarification; no invented figures. |
| AI-006 | Seasonal differences, cloud cover, different sensors and resolutions. | Reported only (experimental). |

## Regression validation for standard changes

Scheduled retraining and other standard changes (AIMS-05-04) do not need a full validation. Instead, an automated regression suite, agreed with the validation team at the first G4, is run on the sealed test set and on the latest audit sample. The change may be released if: all main metrics stay within the tolerance band set at G4 (default ± [1] pp); no subgroup falls below its minimum; the effect on the main published aggregates in a re-run of the last production cycle is not material. The validation team reviews the regression report within [5] working days. If any condition fails, the change is reclassified as significant and a full validation follows.

## Acceptance criteria

Acceptance criteria are agreed at G1 in AIMS-05-02 and confirmed in the validation plan. The table gives the default criteria; deviations require justification by the AI System Owner and approval by the Head of Methodology.

| ID | Default acceptance criteria [initial values to be calibrated] | Basis |
|---|---|---|
| AI-001 | Precision of automatically coded records ≥ [95]% at published level; no ISCO major group or NACE section with precision < [90]%; calibrated scores (ECE ≤ [0.03]); effect on published counts within half the standard error. | Gold-standard sample, parallel run |
| AI-002 | Relative bias of published totals and means ≤ [0.5]%; distribution distance not worse than the reference method; no domain with bias > precision requirement. | Masked-value tests, parallel run |
| AI-003 | Expenditure-weighted misclassification ≤ [2]%; no elementary aggregate with index difference > [0.1] index points vs. reference classification over the parallel period. | Monthly samples, parallel run |
| AI-004 | No confidential-data leakage in tests; harmful output rate ≤ [0.5]% on red-team set; transparency notice present. | Red-team and security tests |
| AI-005 | Factual accuracy ≥ [98]% of figures; hallucination rate ≤ [2]%; 100% of figures with a StatLine source link; zero successful prompt-injection attacks in the test suite. | Evaluation set, security tests |
| AI-006 | Experimental: overall accuracy and per-class recall reported against a reference land-use dataset; no acceptance for publication without full validation. | Benchmark set |

## Independence of validation

- Validation is performed or supervised by the Head of Methodology's team. No member of the AI Development Team that built the model may sign the validation report.

- Where methodology staff helped design the system, the Head of Methodology appoints a different validation lead and records this in the validation plan.

- For systems with a High residual risk, the AIGB may require an additional review by an external party (e.g. another ESS statistical institute or academic partner) [confirm arrangements].

- The validation team may reject a system or attach conditions; disagreement between the AI System Owner and the Head of Methodology is escalated to the AIGB.

## Validation report outline

| # | Section | Content |
|---|---|---|
| 1 | Summary and recommendation | Accept / accept with conditions / reject; key results against acceptance criteria; conditions and deadlines. |
| 2 | System and version | AI-ID, model and data versions, configuration, reference to AIMS-05-02. |
| 3 | Validation plan and independence | Scope, test levels, team composition and independence statement, sealed test set hash. |
| 4 | Data used | Test data, gold-standard samples, evaluation sets; their quality (AIMS-06-02). |
| 5 | Model evaluation results | Metrics, calibration, robustness, subgroup results with tables and charts. |
| 6 | Statistical validation | Effect on aggregates, small domains, coherence, trend-break estimate. |
| 7 | LLM behaviour tests (if applicable) | Factual accuracy, hallucination, refusal, harmful output, prompt injection. |
| 8 | Limitations and residual risks | Known weaknesses, proposed risk entries for AIMS-03-02, monitoring recommendations and drift baselines for AIMS-05-05. |
| 9 | Decision | G4 decision by the Head of Methodology, date, conditions. |

# Records

Validation plan, sealed test set hash, test logs, evaluation sets, validation report and G4 decision are kept by the Head of Methodology for the life of the system plus [10] years under AIMS-04-04 Control of Documented Information.

# Related documents

AIMS-05-01 AI System Lifecycle Procedure; AIMS-05-02 AI Requirements and Design Template; AIMS-05-04 AI Deployment and Release Procedure; AIMS-05-05 AI Operation, Monitoring and Incident Procedure; AIMS-06-01 Data Management for AI Procedure; AIMS-06-02 Data Quality and Provenance Standard; AIMS-03-02 AI Risk Register and Treatment Plan; AIMS-07-01 AI Transparency Procedure; AIMS-08-02 Human Oversight Procedure.

# Open items

| ID | Open item | To be resolved by |
|---|---|---|
| OI-05-03-1 | Calibrate the bracketed acceptance thresholds per system using historical manual coding and editing quality data. | Head of Methodology |
| OI-05-03-2 | Confirm size of gold-standard samples and evaluation sets. | Head of Methodology |
| OI-05-03-3 | Confirm arrangements for external review of High-risk systems. | AIGB |
| OI-05-03-4 | Verify current status of ISO/IEC TS 4213. | AIMS Manager |
