# ZERO CODE: Research and Development Programme

## 2026 Research Record and Technical Development Framework

**Document type:** Research programme and engineering dossier  
**Project:** ZERO CODE, within the broader ZERO research and development programme  
**Reporting period:** 2026  
**Document version:** 0.2  
**Evidence status:** This document records the research direction and proposed methods. It does not invent experimental results, performance metrics, or completed milestones.

## Abstract

ZERO CODE investigates whether natural-language interaction can make the specification, prototyping, and evaluation of software more accessible to people without formal programming experience. The project is situated within the broader ZERO research and development effort undertaken during 2026. Its proposed approach combines multilingual requirement elicitation, structured product specifications, AI-assisted code generation, isolated execution, systematic testing, and explicit human approval. The initial application domain is bounded, low-risk digital products such as informational websites, catalogues, registration forms, and simple business tools. This dossier establishes the research questions, system architecture, experimental protocol, evaluation criteria, safety controls, and reporting requirements needed to turn the programme into a reproducible engineering investigation. Claims about performance are intentionally withheld until supported by documented experiments and artefacts.

## 1. Research context

ZERO CODE is one applied research direction within the broader ZERO R&D programme. The 2026 programme is treated as a research and development period, rather than presenting the project as a finished commercial platform. The purpose of this repository is to preserve technical decisions, research hypotheses, implementation evidence, evaluation results, and limitations in a form that can be inspected and reproduced.

Research integrity requires a clear distinction between (a) work completed, (b) work currently in progress, (c) proposed experiments, and (d) results that have been independently verified. The repository should not label a capability as implemented unless source code and a repeatable test demonstrate it.

## 2. Problem definition

People and small organisations frequently have software needs but lack the programming expertise, time, or resources to implement them. Natural-language interfaces may reduce the effort required to express an idea, but translating an informal request into reliable software is not a single-step generation problem. Requests may be incomplete or contradictory; generated code may fail, omit requirements, or introduce security defects; and users may not know how to assess the result.

The research problem is therefore defined as follows:

> How can a human-supervised AI system transform multilingual, natural-language intent into a structured, testable, and reviewable software artefact while preserving user control and making system limitations observable?

## 3. Research questions and hypotheses

### Research questions

- **RQ1 — Requirements:** Can structured conversational clarification improve the completeness and internal consistency of software requirements supplied by non-programmers?
- **RQ2 — Generation:** For a bounded set of low-risk tasks, to what extent can generated prototypes satisfy requirements recorded in an approved specification?
- **RQ3 — Multilingual interaction:** What usability differences arise when participants express requirements in Nepali, English, or a mixture of both?
- **RQ4 — Verification:** Which combination of automated tests, isolated execution, and human review detects the most consequential defects before a prototype is accepted?
- **RQ5 — User control:** Do explicit approval gates improve users' understanding of, and control over, consequential system actions?

### Working hypotheses

- **H1:** A clarification stage followed by a structured specification will reduce omitted or ambiguous requirements compared with direct prompt-to-code generation.
- **H2:** Generation quality will vary by task complexity and requirement specificity; therefore, performance must be reported by task category rather than as a single aggregate success claim.
- **H3:** Nepali-language interaction will require dedicated evaluation of terminology, code-switching, and intent preservation rather than assuming parity with English.
- **H4:** Combining automated checks with human review will identify failure modes that either method alone may miss.

These are hypotheses to test, not findings.

## 4. Research objectives

1. Define a structured representation of user intent, requirements, constraints, and acceptance criteria.
2. Develop a conversational protocol that identifies missing information and resolves contradictions before generation.
3. Build a constrained prototype pipeline for simple websites and business tools.
4. Establish reproducible evaluation tasks and baseline comparisons.
5. Evaluate Nepali, English, and mixed-language interaction with representative users.
6. Implement safety controls for code execution, data handling, and consequential actions.
7. Publish negative results, known limitations, and reproducibility information alongside successful demonstrations.

## 5. Scope and exclusions

### Initial scope

- Informational websites and landing pages.
- Small-business product catalogues.
- Registration, contact, and enquiry forms.
- Simple internal tools with limited data models.
- Nepali and English requirement intake, including mixed-language input.

### Exclusions for the initial research phase

- Safety-critical systems or software controlling physical infrastructure.
- Medical diagnosis, legal decision-making, or financial execution.
- Autonomous publication, deletion, purchasing, or deployment without explicit user approval.
- Claims of production security or reliability without dedicated verification.

## 6. Proposed system architecture

![ZERO CODE system architecture](../assets/zero-code-system-architecture.svg)

The system separates intent capture, specification, generation, and verification. Each stage should produce an inspectable artefact and a record of its inputs and outputs. The diagram is a reference architecture, not evidence that each component has been implemented.

```mermaid
flowchart TD
  A[User expresses idea] --> B[Conversation and clarification]
  B --> C[Structured product specification]
  C --> D{User approves specification?}
  D -- No --> B
  D -- Yes --> E[Planning and code generation]
  E --> F[Isolated build and preview environment]
  F --> G[Automated tests and static checks]
  G --> H[Human review against acceptance criteria]
  H --> I{Accepted?}
  I -- No --> B
  I -- Yes --> J[Export or deployment preparation]
  J --> K[User-controlled release]
```

### Architectural components

| Component | Responsibility | Required evidence |
|---|---|---|
| Interaction layer | Capture user intent in Nepali or English | Recorded test prompts and interaction logs with personal data removed |
| Clarification engine | Identify missing, ambiguous, or conflicting requirements | Requirement-completeness rubric and annotated examples |
| Specification layer | Convert intent into a structured, versioned product brief | Schema, validation rules, and sample specifications |
| Planning and generation | Produce application plan and source code | Versioned prompts/configuration, generated source, and build logs |
| Isolated execution | Run generated code with resource and network restrictions | Environment configuration and isolation tests |
| Verification | Test functionality, quality, and security properties | Test suites, results, defect records, and review notes |
| Approval and release | Keep consequential actions under user control | Approval records and deployment checklist |

## 7. Experimental methodology

### 7.1 Task set

Construct a fixed benchmark of representative tasks at multiple complexity levels. Each task must include a reference requirement specification and observable acceptance criteria. Example task classes include a static information page, a product catalogue, a contact form, and a simple registration workflow.

### 7.2 Baselines

Compare at least two workflows where feasible:

1. **Direct-generation baseline:** one natural-language request is passed to the generation system without a structured clarification stage.
2. **Proposed workflow:** clarification, specification review, generation, automated verification, and human review.

Keep model versions, prompts, task inputs, runtime environment, and evaluation criteria fixed or explicitly record changes. Do not compare runs as if they were controlled when these variables differ.

### 7.3 Participants and usability

Recruit participants who represent the intended non-programmer audience. Record relevant experience categories without collecting unnecessary personal information. Use the same task instructions across language conditions where possible. Obtain informed consent before collecting recordings or interaction logs. Report recruitment method, sample size, exclusions, and limitations.

### 7.4 Reproducibility

For every experiment, record:

- Experiment identifier, date, and responsible researcher.
- Task identifier and exact input prompt.
- Model/provider and version, configuration, and relevant parameters.
- System commit or release identifier.
- Runtime environment and dependencies.
- Generated artefacts and test logs, with secrets and personal data removed.
- Evaluation rubric, scores, reviewer notes, and known confounders.

## 8. Evaluation measures

| Dimension | Example measure | Reporting requirement |
|---|---|---|
| Requirement quality | Required fields captured; unresolved ambiguity count | Define rubric and report per task |
| Functional correctness | Acceptance tests passed / total applicable tests | Publish test definitions and failure details |
| Build reliability | Successful builds / attempted builds | Include all valid attempts and explain exclusions |
| Iteration efficiency | Number of clarification and repair cycles | Report distribution, not only the mean |
| Usability | Task completion, time on task, participant feedback | Describe participants and study procedure |
| Language fidelity | Human-rated preservation of intent across Nepali/English input | Use qualified reviewers and a documented rubric |
| Safety | Defects found, severity, and whether controls prevented unsafe actions | Document threat model and test coverage |

No numerical result should be inserted until the underlying run records and calculation method are available.

## 9. Safety, privacy, and human oversight

- Execute generated code in isolated environments with resource limits and restricted permissions.
- Treat model-generated code and external content as untrusted input.
- Require explicit user approval before publishing, deleting, overwriting, purchasing, or invoking paid services.
- Do not request passwords, API keys, or private credentials in conversational prompts.
- Minimise collection of personal data; define retention and deletion procedures before user studies.
- Make generated files, dependencies, and actions visible to the user.
- Communicate uncertainty and known limitations; do not describe unverified output as secure or production-ready.
- Maintain an incident and defect log, including failures that occur during testing.

## 10. Limitations and threats to validity

Early prototypes may perform differently across task types, languages, model versions, and user experience levels. A small or convenience-based participant sample may not represent the wider population. Model and provider updates can reduce reproducibility. Human scoring can introduce reviewer bias. Automated tests only measure the properties encoded in those tests and cannot establish general software correctness or security. These limitations must accompany any reported findings.

## 11. Research artefacts and repository protocol

Recommended evidence structure:

```text
research/
  protocols/       # Study plans, task definitions, evaluation rubrics
  experiments/     # Run manifests and result summaries
  datasets/        # Dataset descriptions and approved, de-identified data
  figures/         # Reproducible diagrams and plots
  decisions/       # Architecture decision records
  logs/            # Sanitised build, test, and defect logs
```

Every reported result should link to its experiment record, source revision, and evaluation method. Do not commit participant-identifiable information, credentials, private datasets, or raw logs containing sensitive data.

## 12. Conclusion

ZERO CODE is framed as an empirical research and engineering programme within ZERO's wider 2026 R&D work. Its central contribution is not merely generating code from a prompt, but investigating a controlled and measurable process that connects human intent to testable software while retaining human review and authority. The next step is to populate this framework with the actual 2026 research log, implementation history, experiment records, datasets, and verified results. Until those materials are linked, this document should be read as the programme's research framework rather than evidence that its hypotheses have been confirmed.

## References and source policy

This initial dossier does not cite external empirical claims. Add references only when the cited publication has been checked and its relevance recorded. Prefer peer-reviewed research, standards, official technical documentation, and primary experimental records. Record full bibliographic metadata and access dates for web sources.

---

**ZERO AI Research and Development — ZERO CODE workstream**
