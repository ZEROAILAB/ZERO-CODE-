# ZERO CODE
### Build Everything With AI.

![ZERO CODE — Build Everything With AI](assets/zero-code-hero.svg)

ZERO CODE is an AI-assisted platform concept that aims to help anyone turn ideas into digital products using everyday language, without needing to write code. It is being designed with Nepal's entrepreneurs, students, small businesses, creators, and community organisations in mind.

> Describe what you want to build. ZERO CODE helps turn that idea into a plan, a prototype, and a clear path toward launch.

**Status:** Early-stage research and engineering project. This repository contains the product vision, proposed architecture, safety principles, roadmap, and a small runnable example. It is not yet a complete AI app builder.

## What is ZERO CODE for?

![ZERO CODE application scope](assets/what-zero-code-is-for.svg)

ZERO CODE is intended to help non-programmers create bounded digital tools: small-business websites and catalogues, student projects, and simple portals for founders and community organisations. These are target use cases, not claims of completed product capability.

## How ZERO CODE works

![ZERO CODE workflow](assets/how-zero-code-works.svg)

The proposed workflow moves through six stages: describe the idea, clarify requirements, approve a structured specification, generate a prototype, verify it, and review it with the user.

## Why ZERO CODE?

People have useful digital ideas, but building software often requires programming knowledge, money, and access to technical teams. ZERO CODE aims to lower that barrier.

A shop owner could create an online catalogue. A student could prototype a project. A small organisation could build a registration portal. The goal is to make software creation more accessible, starting with Nepal.

## Who it is for

- Small business owners who need a website, catalogue, or ordering flow.
- Students and educators building learning projects.
- Founders validating early product ideas.
- Community organisations creating information or registration portals.
- Creators who want simple websites and digital tools.

## Example use case

A grocery shop owner might write in Nepali: "मलाई मेरो किराना पसलको लागि वेबसाइट चाहियो। सामानको सूची, मूल्य, र अर्डर गर्ने सुविधा राखिदिनुहोस्।"

ZERO CODE should clarify the shop name, delivery area, and contact method; propose a catalogue and order form; ask the owner to review the plan; then generate a starter website and explain how to test it.

## Proposed system architecture

![ZERO CODE system architecture](assets/zero-code-system-architecture.svg)

The architecture separates the user interface, API, conversation orchestration, structured product specification, model adapter, code generation, isolated execution, persistent data, and operational controls. It is a reference design to validate during implementation, not a claim that all components are already deployed.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for component responsibilities and proposed technology choices.

## Nepali and English language pipeline

![ZERO CODE multilingual pipeline](assets/zero-code-language-pipeline.svg)

The research direction is to preserve the user's intent across Nepali, English, and mixed-language requests, then convert the request into one shared structured specification. Language quality must be evaluated rather than assumed.

## Research and development

![ZERO 2026 research and development cycle](assets/zero-rnd-cycle-2026.svg)

The R&D cycle separates research questions, engineering implementation, evaluation, and evidence-based documentation. The [2026 research dossier](research/RESEARCH_AND_RND_2026.md) defines research questions, proposed methods, evaluation measures, and evidence standards. It is a research framework; experimental findings will be added only when supported by recorded runs and verifiable evidence.

## Security and human oversight

![ZERO CODE security model](assets/zero-code-security-model.svg)

Generated code is untrusted and should run in a restricted, disposable environment. Publishing, deletion, overwriting, payments, and external integrations require explicit user approval. The diagram describes design intent; actual isolation and security controls require implementation and testing.

See [docs/SAFETY.md](docs/SAFETY.md).

## Development roadmap

![ZERO CODE development roadmap](assets/zero-code-roadmap.svg)

Milestones should be marked complete only when implementation and verification evidence are linked. See [docs/ROADMAP.md](docs/ROADMAP.md) for the task-level roadmap.

## Quick start: run the example

Requirements: Python 3.10 or newer.

Clone this repository:

    git clone https://github.com/ZEROAILAB/ZERO-CODE-.git
    cd ZERO-CODE-
    python examples/create_product_brief.py

The example creates a reviewable product brief. It does not call an AI model or generate a production application yet.

## Contributing

![ZERO CODE contribution workflow](assets/zero-code-contribution-workflow.svg)

Read [CONTRIBUTING.md](CONTRIBUTING.md), review the documents in `docs/`, and open an issue before making major changes. Contributions should include rationale, verification steps, and known limitations.

---

**ZERO CODE by ZERO AI**  
*Your idea deserves a way to become real.*
