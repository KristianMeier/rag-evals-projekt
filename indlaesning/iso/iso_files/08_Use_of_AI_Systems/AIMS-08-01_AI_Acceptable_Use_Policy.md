Statistics Netherlands (CBS)

AI Management System (AIMS) – ISO/IEC 42001:2023

AI Acceptable Use Policy

| Document ID | AIMS-08-01 |
|---|---|
| Title | AI Acceptable Use Policy |
| Version | 0.1 |
| Status | Draft |
| Owner (role) | AIMS Manager |
| Approver (role) | AI Governance Board (AIGB) |
| Classification | CBS Internal |
| Date | 10 December 2026 |
| ISO/IEC 42001 reference | Annex A.9.2, A.9.3 |

Document control

| Version | Date | Author (role) | Change |
|---|---|---|---|
| 0.1 | 10 December 2026 | AIMS Manager | First draft for review (Session 4 of AIMS build). |

This is an illustrative model document prepared as part of a documented AI Management System. Items in [square brackets] are placeholders to be confirmed by CBS.

# 1  Purpose

AI tools can save time and improve our work. They can also leak confidential data, produce convincing nonsense and copy other people’s work. This policy tells you, in plain words, how to use AI at CBS safely and responsibly. If you remember only one thing: never put confidential survey or register data, or personal data, into an AI tool that CBS has not approved for it.

# 2  Scope

This policy applies to everyone who works for or on behalf of CBS – employees, trainees, temporary staff and contractors – at every location, on CBS devices and on private devices used for CBS work. It covers all AI tools: the CBS generative AI assistant (AI-004), AI systems used in statistical production (AI-001 to AI-003, AI-006), the public assistant (AI-005) when you work on it, and any external AI service or AI feature built into other software.

# 3  References

- ISO/IEC 42001 Annex A.9.2 (processes for responsible use) and A.9.3 (objectives for responsible use).

- EU AI Act Art. 5 (prohibited practices) and Art. 50 (transparency).

- CBS Act and Regulation (EC) No 223/2009 – statistical confidentiality.

- GDPR/UAVG; BIO2; CBS information security policy and code of conduct [confirm titles].

# 4  Terms

- AI tool – any software that uses AI to produce text, code, images, predictions or classifications.

- Approved tool – an AI tool listed on the intranet page “Approved AI tools” for a stated type of use.

- Confidential microdata – data about individual persons, households or businesses that CBS receives for statistics, such as survey answers and register records.

- Other terms: see AIMS-00-02 Terms, Definitions and Abbreviations.

# 5  Roles and responsibilities

| Who | What is expected |
|---|---|
| Every user | Follow this policy; complete the required training (AIMS-04-02); sign the acknowledgement; report mistakes and concerns. |
| Line managers | Make sure their team knows and follows the policy; approve the business need for new tool requests. |
| AIMS Manager | Owns the policy and the list of approved tools; handles tool requests. |
| CISO and DPO | Assess security and privacy of AI tools; investigate breaches of this policy. |
| AIGB | Approves this policy and decides on tools with High risk. |

# 6  Rules for using AI

## 6.1  The ten golden rules

| 1 | Use only approved AI tools for CBS work, and only for the uses they are approved for. |
|---|---|
| 2 | Never enter confidential microdata, personal data or data classified above the tool’s limit. |
| 3 | You are responsible for everything you produce with AI. Check it before you use it. |
| 4 | Check facts, figures, sources and quotes against the original. AI makes things up. |
| 5 | Never use AI output as an official CBS figure. Official figures come from our statistical processes. |
| 6 | Be open: say when AI made a substantial contribution to your work. |
| 7 | Respect copyright and licences; do not ask AI to reproduce other people’s work. |
| 8 | Review, test and understand AI-generated code before it goes into any CBS system. |
| 9 | Never use AI for the practices listed in section 6.8. |
| 10 | Report mistakes, leaks and worries at once. Reporting quickly is always the right thing to do. |

## 6.2  Approved tools

The current list is kept on the intranet. At the date of this policy it looks like this:

| Tool | Allowed for | Not allowed |
|---|---|---|
| CBS AI assistant (AI-004, via the CBS LLM gateway) | Drafting and summarising texts, translation, brainstorming, coding support, using documents up to [CBS Internal] | Confidential microdata; special categories of personal data; documents classified above [CBS Internal] |
| AI features in standard office software [confirm which are enabled] | As enabled by IT for general office work | Same restrictions as above |
| Production AI systems (AI-001 to AI-003) | Only within their statistical process, by trained staff, as described in the user documentation | Any other purpose |
| Public AI services not on the list (free chatbots, translation sites, image generators) | Only general, public information that contains nothing about CBS work in progress | Any CBS data, documents, unpublished figures, code or personal data |

## 6.3  Data you must protect

| Type of information | CBS AI assistant (AI-004) | Non-approved AI tools |
|---|---|---|
| Published statistics, public web pages | Allowed | Allowed |
| Internal documents without personal data (CBS Internal) | Allowed | Not allowed |
| Unpublished figures and results before release | Not allowed [unless approved for a specific environment] | Not allowed |
| Confidential microdata (survey answers, register records, business data) | Never | Never |
| Personal data of colleagues, respondents or citizens | Only minimal, non-sensitive data where needed [DPO to confirm] | Never |
| Special categories (health, ethnicity, criminal data) and BSN | Never | Never |
| Passwords, keys, security details | Never | Never |

When in doubt, leave it out – or ask the CISO or DPO first.

## 6.4  Checking AI output

AI output can look perfect and still be wrong. Before you use it: check every figure against StatLine or the source; check that sources and references exist and say what the AI claims; read the whole text for errors, bias and tone; and make sure it fits CBS standards for independence and impartiality. For production systems (AI-001 to AI-003) follow the oversight instructions in AIMS-08-02 Human Oversight Procedure.

## 6.5  Being open about AI use

- Tell your reviewer or manager when AI made a substantial contribution to a document, analysis or code.

- Texts that CBS publishes are always reviewed and approved by a person who takes editorial responsibility. Where AI generated a substantial part of a published text, follow the disclosure guidance of Communications [to be issued], in line with AIMS-07-01 AI Transparency Procedure.

- Images, audio or video made or changed with AI that could look real must always be labelled as AI-generated.

- Never present AI output as the view of an expert or of CBS without that person’s or CBS’s approval.

## 6.6  Intellectual property

Do not upload copyrighted material from others (books, paid articles, licensed data) unless the licence allows it. Do not ask an AI tool to reproduce protected works or imitate a specific living author, artist or brand. Ownership of AI output may be unclear, so treat it as a draft that you make your own. Respect the licence terms of web sources and datasets used in AI-003 and AI-006.

## 6.7  Code generated by AI

- Treat AI-generated code like code from an unknown colleague: read it, understand it, test it.

- It goes through the normal peer review and testing before it is used in any statistical process or IT system; reviewers are told that AI was used.

- Never paste secrets, credentials, internal hostnames or production data into a prompt.

- Check that suggested libraries exist, are maintained and are allowed by CBS; check licences of suggested code fragments.

## 6.8  Never allowed

The following practices are prohibited by the EU AI Act (Art. 5) and are never allowed at CBS, whatever the tool or purpose:

- manipulating people with subliminal or deliberately deceptive techniques that distort their behaviour and can cause harm;

- exploiting vulnerabilities of people because of age, disability or social or economic situation;

- social scoring – rating people on their social behaviour or traits in a way that leads to unjustified or disproportionate treatment;

- predicting that a person will commit a crime based only on profiling or personality traits;

- building facial recognition databases by untargeted scraping of images from the internet or CCTV;

- recognising emotions of people at work or in education (except for medical or safety reasons);

- biometric categorisation to infer sensitive characteristics such as race, political opinions, religion or sexual orientation;

- real-time remote biometric identification in public spaces for law enforcement;

- generating or manipulating realistic intimate or sexually explicit images of an identifiable person without consent, and generating child sexual abuse material (prohibitions added by Regulation (EU) 2026/1744, applicable from 2 December 2026 [verify]).

In addition, CBS does not allow AI to be used to: take decisions about individual respondents, businesses or staff; re-identify persons or businesses in statistical data; monitor or assess staff performance; or produce statistics that bypass the approved statistical process.

## 6.9  Requesting a new AI tool

- Submit a request via the IT service portal (“New AI tool”) describing the business need, data involved and users. Your manager confirms the need.

- The AIMS Manager screens the request; the CISO and DPO assess security and privacy; Procurement applies AIMS-09-02 AI Procurement Requirements Checklist if the tool is bought.

- If the tool is an AI system that will be used in a CBS process, it is registered in AIMS-05-06 AI System Inventory and follows AIMS-05-01 AI System Lifecycle Procedure, including risk and impact assessment.

- The decision (approved, approved with conditions, rejected) is recorded and the approved tools list updated. Target lead time: [20 working days] for low-risk tools.

## 6.10  Mistakes, concerns and breaches

If you entered data you should not have, or AI output caused a problem, report it immediately to the IT service desk (security incident) and your manager. Prompt reporting of an honest mistake is treated as good conduct. Concerns about how an AI system behaves can be raised through AIMS-02-04 AI Concern Reporting Procedure.

Breaches are assessed case by case. Depending on seriousness and intent, consequences range from a conversation and extra training, to withdrawal of access to AI tools, to disciplinary measures under the applicable employment rules, and for contractors to contractual measures. Deliberate disclosure of confidential microdata may also breach the CBS Act and criminal law.

# 7  Records

- Signed acknowledgements – HR / L&D. Tool requests and decisions – AIMS Manager. Approved tools list (versions) – AIMS Manager. Breach investigations – CISO/DPO. Retention per AIMS-04-04 Control of Documented Information.

- Use of AI-004 is logged in the LLM gateway for security purposes; logs are not used to assess individual performance [subject to Works Council consent – verify].

# 8  Related documents

| Document ID | Title | Relationship |
|---|---|---|
| AIMS-02-01 | AI Policy | Policy basis |
| AIMS-02-03 | Responsible AI Principles | Principles behind the rules |
| AIMS-04-02 | AI Competence and Literacy Programme | Required training |
| AIMS-07-01 | AI Transparency Procedure | Disclosure of AI use to the public |
| AIMS-08-02 | Human Oversight Procedure | Oversight of production systems |
| AIMS-02-04 | AI Concern Reporting Procedure | Concern reporting |

# Annex – Acknowledgement form

I confirm that I have read and understood AIMS-08-01 AI Acceptable Use Policy (version ___). I will use AI tools for CBS work only in line with this policy. I understand that I must never enter confidential microdata or personal data into non-approved AI tools, that I am responsible for checking AI output I use, and that breaches may lead to measures.

| Name |  |
|---|---|
| Personnel or contractor number |  |
| Department / unit |  |
| Location (The Hague / Heerlen / Bonaire) |  |
| Training completed (Tier 0 / Tier 1) |  |
| Date |  |
| Signature |  |

In practice the acknowledgement is recorded electronically in the LMS at the end of the Tier 0 e-learning.
