Statistics Netherlands (CBS)

AI Management System (ISO/IEC 42001:2023)

AIMS-06-02

Data Quality and Provenance Standard

| Title | Data Quality and Provenance Standard |
|---|---|
| Document ID | AIMS-06-02 |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | Head of Methodology |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 references | Annex A controls A.7.4, A.7.5 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | Head of Methodology | First draft (Session 3 of the AIMS documentation project) for review by the stakeholders named in section 5. |

This is an illustrative model document prepared as part of a documented AI Management System. Text in [square brackets] is a placeholder that must be confirmed before approval; all placeholders are listed in the final section.

# Purpose and scope

This standard sets the minimum quality requirements for data used to develop, validate and operate AI systems at CBS, how quality is measured, and the provenance and lineage metadata that must be kept. It implements A.7.4 (quality of data for AI systems) and A.7.5 (data provenance). It applies to all datasets covered by AIMS-06-01 Data Management for AI Procedure and is checked at gate G2 of AIMS-05-01 AI System Lifecycle Procedure.

The standard extends the ESS quality dimensions that CBS already applies to statistical outputs with dimensions that matter specifically for training and test data: representativeness, label quality, completeness and timeliness of the data relative to the population the model will meet in production.

# References, terms and roles

References: ISO/IEC 42001:2023 A.7.4, A.7.5; ISO/IEC 5259 series on data quality for analytics and ML [verify parts published]; ESS Quality Assurance Framework; European Statistics Code of Practice; "Datasheets for Datasets" (Gebru et al.) as model for section 5.2. Terms: AIMS-00-02 Terms, Definitions and Abbreviations. Roles: the Head of Methodology owns this standard and co-approves G2 with the DPO; the AI Development Team measures quality and completes datasheets; the AI System Owner accepts residual data limitations; the validation team checks test-data quality (AIMS-05-03).

# Quality dimensions

| Dimension | Meaning for AI data | How it is measured |
|---|---|---|
| Relevance (ESS) | The data correspond to the intended purpose and the population and concepts of the target statistic. | Mapping of variables to concepts; coverage of target population and classification version. |
| Accuracy and reliability (ESS) | Values and labels are correct; errors are known and limited. | Error rates from audit or re-interview samples; edit-failure rates; label accuracy against gold standard. |
| Timeliness and punctuality (ESS) | Data are recent enough to reflect current conditions (e.g. new occupations, new products). | Age of data relative to deployment period; share of records from the last [12] months. |
| Coherence and comparability (ESS) | Same concepts, classifications and versions across sources and over time. | Classification version check; comparison of distributions with published statistics. |
| Accessibility and clarity (ESS) | Data are documented and understandable to validators and auditors. | Datasheet completeness score. |
| Representativeness | Training and test data reflect the production population, including small domains and subgroups. | Distribution comparison with the frame or production data; counts per subgroup and class; minimum cell sizes. |
| Label quality | Labels are consistent and follow versioned coding instructions. | Inter-coder agreement (e.g. Cohen's kappa), share of disputed labels, label noise estimates. |
| Completeness | Required variables and records are present; missingness is understood. | Missing-value rates per variable; missingness patterns per subgroup. |
| Integrity | Data have not been altered without record. | Hashes and version identifiers; provenance record. |

# Minimum quality requirements

The requirements below are defaults [initial values to be confirmed by the Head of Methodology]. A dataset that does not meet a requirement may still be approved at G2 if the AI System Owner accepts the limitation, it is recorded in the datasheet and risk register (AIMS-03-02 AI Risk Register and Treatment Plan), and mitigation is planned.

Table 1 – Minimum requirements and measurement

| Dimension | Minimum requirement | Measurement | Applies to |
|---|---|---|---|
| Label quality | Inter-coder agreement on double-coded sample ≥ [0.80] kappa at published level; gold-standard labels resolved by senior coder. | Double coding of ≥ [10]% or ≥ [1,000] records | AI-001, AI-003, AI-006 |
| Representativeness | Every class and subgroup that is published separately has at least [50] training and [30] test records, or is flagged as low-support and monitored. | Counts per class/subgroup vs. production distribution | AI-001, AI-002, AI-003 |
| Representativeness – population | Distribution of key variables in training data within [5] pp of production data, or weighting applied. | Comparison with frame or latest production batch | All |
| Completeness | Missingness per variable documented; no variable with > [30]% missing used as feature without justification. | Missing-value profile | AI-002 especially |
| Timeliness | At least [50]% of training records from the last [24] months, or documented reason; test set from most recent period. | Record dates | AI-001, AI-003 |
| Coherence | One classification version per dataset; conversions documented (e.g. NACE Rev. 2 to Rev. 2.1 [verify timing]). | Version check | AI-001, AI-003 |
| Accuracy of source | Known error rate of source data documented; register data quality indicators from the data source owner attached. | Source quality reports | All |
| LLM retrieval corpus | 100% of corpus from published CBS content; each item has a source ID and publication date; stale tables flagged. | Corpus index audit | AI-005 |
| Integrity and documentation | Datasheet 100% complete for mandatory fields; hash recorded for each dataset version. | Datasheet check at G2 | All |

## Application to the CBS use cases

| ID | Specific quality concerns | Additional requirement |
|---|---|---|
| AI-001 | Rare occupations and activities have few labelled examples; manual codes from different years may follow different coder instructions; answers from telephone interviews are shorter than web answers. | Report support per 4-digit code; harmonise or flag labels from older instructions; stratify test set by survey mode. |
| AI-002 | Register data may change definitions between deliveries; missingness is not random (e.g. non-response of large businesses). | Attach register change notes from the data source owner; analyse missingness mechanism before training. |
| AI-003 | Scraped descriptions are incomplete or contain marketing text; product assortment changes quickly; some retailers dominate the data. | Field completeness check per retailer; minimum share of recent products; check that no single retailer exceeds [x]% of training data without weighting. |
| AI-004 | No CBS training data; quality concerns relate to prompts and supplier model documentation. | Supplier information on training data and known limitations obtained via AIMS-09-01. |
| AI-005 | Retrieval corpus may contain outdated or revised figures; tables with similar titles may confuse retrieval. | Corpus refreshed with each StatLine release; revised tables replace old versions; metadata on period and status (provisional/definitive) indexed. |
| AI-006 | Cloud cover, seasonal effects and differences between image years; reference land-use labels may be outdated. | Image quality filter thresholds documented; reference labels dated and their age reported. |

## When quality is measured

| Moment | Measurement | Responsible (role) |
|---|---|---|
| Gate G2 (first use) | Full assessment against Table 1; datasheet and provenance record reviewed. | AI Development Team; Head of Methodology approves |
| Before each retraining | Delta assessment of new data: representativeness, label quality of new labels, classification version. | AI Development Team |
| Each production cycle | Input data checks feeding monitoring (completeness, ranges, drift) per AIMS-05-05. | AI Development Team |
| Annual re-evaluation (G6) | Review of datasheets and accepted limitations; update of quality requirements if needed. | AI System Owner with Head of Methodology |

## Handling quality deficiencies

Where data do not meet a minimum requirement, the AI Development Team proposes one or more of the following measures, in order of preference: (1) improve the data (extra labelling, better source, correcting errors); (2) adjust the design (re-weighting, merging rare classes for automatic processing, routing affected subgroups to human review); (3) restrict the intended purpose (e.g. no automatic coding for affected classes); (4) accept the limitation with enhanced monitoring. Options (3) and (4) require acceptance by the AI System Owner and an entry in AIMS-03-02; the limitation is described in the technical documentation and, where it affects published statistics, in the quality report of the statistic.

# Provenance and lineage

## Provenance metadata fields

Every dataset version used in an AI system has a provenance record with the fields below. Records are stored with the dataset in the [metadata/lineage tool – confirm] and referenced from AIMS-05-02 Part G.

| Field | Content | Mandatory |
|---|---|---|
| Dataset ID and version | Unique identifier and version number; hash of content. | Yes |
| Data category | Per AIMS-06-01 Table 1. | Yes |
| Origin | Source system, survey or register, website, image provider; data source owner (unit). | Yes |
| Legal basis and licence | CBS Act / GDPR basis; licence or terms of use; reference to source assessment. | Yes |
| Collection period | Reference period and collection dates. | Yes |
| Acquisition date and method | Delivery, extraction query, scraper version, API. | Yes |
| Transformations | Ordered list of processing steps with script versions (cleaning, linkage, labelling, splitting). | Yes |
| Parent datasets | IDs and versions of input datasets (lineage). | Yes |
| Classification versions | e.g. ISCO-08, NACE/SBI version, COICOP version. | If applicable |
| Labelling details | Coder instructions version, coders (role), agreement statistics. | If labelled |
| Synthetic flag | Whether and how data were generated synthetically. | Yes |
| Confidentiality class and location | Class and storage environment. | Yes |
| Used by | AI-IDs and model versions trained or tested with this dataset. | Yes |
| Retention and deletion | Planned deletion date; deletion record. | Yes |

## Datasheet for datasets – template

The datasheet is completed by the AI Development Team for each dataset used for training, validation or testing, and reviewed at G2.

| Section | Questions to answer | Entry |
|---|---|---|
| 1 Motivation | For which AI system and purpose was the dataset created? Who requested it (role)? | [Enter] |
| 2 Composition | What do records represent? How many records and variables? Which subgroups and classes, with counts? Does it contain personal or confidential data? | [Enter] |
| 3 Collection | How, when and from which sources were data obtained? Sampling method? Legal basis and licence? | [Enter] |
| 4 Preparation and labelling | What cleaning, linkage and labelling were done? Coder instructions version? Agreement statistics? | [Enter] |
| 5 Quality assessment | Results against Table 1 minimum requirements; known errors and gaps; accepted limitations. | [Enter] |
| 6 Uses | Intended uses; uses to avoid; splits and sealed test-set hash. | [Enter] |
| 7 Distribution and access | Where stored, who has access, sharing restrictions. | [Enter] |
| 8 Maintenance | Update frequency, version history, retention and deletion date, contact (role). | [Enter] |

## Worked example – datasheet extract for AI-001 training data

The example below shows the expected level of detail. Values in brackets are illustrative and must be replaced with actual figures.

| Section | Example content |
|---|---|
| 1 Motivation | Created to train and validate the AI-001 occupation coder (ISCO-08, 4-digit) for [Labour Force Survey]; requested by the AI System Owner of AI-001. |
| 2 Composition | [n] free-text occupation answers with manual codes, reference years [2021–2025]; [m] distinct 4-digit codes, of which [k] with fewer than 50 examples (listed in appendix). Contains free text that may include names of employers; direct identifiers removed; confidential microdata. |
| 3 Collection | Extracted from the survey processing system by query [ID, version] on [date]; legal basis CBS Act; personal data under GDPR Art. 6(1)(e) and Art. 89. |
| 4 Preparation and labelling | Duplicates removed ([x] records); texts normalised (lower case, spelling variants); labels from production coding under coder instructions [v3, v4] harmonised to v4; double-coded sample of [1,500] records with kappa [0.84]. |
| 5 Quality assessment | Meets Table 1 except representativeness for [k] rare codes (accepted by AI System Owner; routed to manual coding; risk entry [R-xx] in AIMS-03-02). |
| 6 Uses | Training and validation of AI-001 only; test set = reference year [2025], sealed (hash [...]); not to be used for analyses of individuals. |
| 7 Distribution and access | Stored in [secure environment]; access AI Development Team for AI-001 and validation team. |
| 8 Maintenance | Extended yearly with newly coded records; version [1.0]; deletion planned [life of system + 5 years]. |

# Records, related documents and open items

Records: datasheets, provenance records, quality measurement results and accepted limitations, kept under AIMS-04-04 Control of Documented Information for the retention periods in AIMS-06-01. Related documents: AIMS-06-01 Data Management for AI Procedure; AIMS-05-01; AIMS-05-02; AIMS-05-03 AI Verification and Validation Procedure; AIMS-03-02; AIMS-04-01 AI Resources Documentation.

| ID | Open item | To be resolved by |
|---|---|---|
| OI-06-02-1 | Confirm all bracketed minimum requirements. | Head of Methodology |
| OI-06-02-2 | Confirm metadata/lineage tool for provenance records. | AIMS Manager |
| OI-06-02-3 | Verify which parts of ISO/IEC 5259 are published and relevant. | Head of Methodology |
| OI-06-02-4 | Verify timing of classification version changes (NACE Rev. 2.1, COICOP 2018) at CBS. | Head of Methodology |
