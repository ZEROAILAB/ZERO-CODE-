# ZERO CODE
### Build Everything With AI.

![ZERO CODE — Build Everything With AI](assets/zero-code-hero.svg)


ZERO CODE is an AI-assisted platform concept that aims to help anyone turn ideas into digital products using everyday language, without needing to write code. It is being designed with Nepal's entrepreneurs, students, small businesses, creators, and community organisations in mind.

> Describe what you want to build. ZERO CODE helps turn that idea into a plan, a prototype, and a clear path toward launch.

**Status:** Early-stage project. This repository contains the product vision, proposed architecture, safety principles, roadmap, and a small runnable example. It is not yet a complete AI app builder.

## What is ZERO CODE for?

![ZERO CODE application scope](assets/what-zero-code-is-for.svg)

ZERO CODE is intended to help non-programmers create bounded digital tools: small-business websites and catalogues, student projects, and simple portals for founders and community organisations. These are target use cases, not claims of completed product capability.

## How ZERO CODE works

![ZERO CODE workflow](assets/how-zero-code-works.svg)

The proposed workflow moves through six stages: describe the idea, clarify requirements, approve a structured specification, generate a prototype, verify it, and review it with the user.

## Why ZERO CODE?

People have useful digital ideas, but building software often requires programming knowledge, money, and access to technical teams. ZERO CODE aims to lower that barrier.

A shop owner could create an online catalogue. A student could prototype a project. A small organisation could build a registration portal. The goal is to make software creation more accessible, starting with Nepal.

## How it should work

1. **Describe** the idea in everyday language, in Nepali or English.
2. **Clarify** requirements through simple questions.
3. **Plan** the pages, features, users, and data.
4. **Generate** an initial interface and application code.
5. **Preview** the result and request changes conversationally.
6. **Test** the product with guided checks.
7. **Prepare to launch** with deployment instructions and a checklist.

Human idea → clear specification → generated product → human review → launch.

## Who it is for

- Small business owners who need a website, catalogue, or ordering flow.
- Students and educators building learning projects.
- Founders validating early product ideas.
- Community organisations creating information or registration portals.
- Creators who want simple websites and digital tools.

## Example use case

A grocery shop owner might write in Nepali: "मलाई मेरो किराना पसलको लागि वेबसाइट चाहियो। सामानको सूची, मूल्य, र अर्डर गर्ने सुविधा राखिदिनुहोस्।"

ZERO CODE should clarify the shop name, delivery area, and contact method; propose a catalogue and order form; ask the owner to review the plan; then generate a starter website and explain how to test it.

## Research and development

The 2026 research framework, research questions, proposed architecture, experimental methodology, evaluation measures, and evidence standards are documented in [Research and R&D 2026](research/RESEARCH_AND_RND_2026.md). This is a research plan; experimental findings will be added only when supported by recorded runs and verifiable evidence.

## Research and development cycle

![ZERO 2026 research and development cycle](assets/zero-rnd-cycle-2026.svg)

The R&D cycle separates research questions, engineering implementation, evaluation, and evidence-based documentation. See the [2026 research dossier](research/RESEARCH_AND_RND_2026.md) for the methodology and reporting standards.

## Repository contents

- Product vision and intended users.
- Proposed system architecture and workflow diagrams.
- Development roadmap and MVP boundaries.
- Safety principles for generated code and user data.
- A small Python example that turns user answers into a structured product brief.

## Quick start: run the example

Requirements: Python 3.10 or newer.

Clone this repository:

    git clone https://github.com/ZEROAILAB/ZERO-CODE-.git
    cd ZERO-CODE-
    python examples/create_product_brief.py

The example creates a reviewable product brief. It does not call an AI model or generate a production application yet.

## Proposed architecture

The planned system has a builder interface, application API, conversation orchestrator, product-specification service, AI model adapter, code-generation layer, isolated preview and testing environment, and an export or deployment workflow.

See docs/ARCHITECTURE.md for the architecture diagram and design principles.

## Safety and user control

- Show users what will be generated before important actions.
- Require explicit approval before publishing, deleting, overwriting, or using paid services.
- Never ask users to paste passwords, API keys, or private credentials into chat.
- Run generated code in isolated environments with resource limits.
- Explain data collection and obtain consent before handling personal information.
- Clearly label generated code as needing review and testing.
- Do not promise that generated software is secure or production-ready without verification.

## Roadmap

- [x] Document product vision and initial audience.
- [x] Document proposed architecture and safety principles.
- [x] Add a small product-brief example.
- [ ] Validate requirements with non-technical users in Nepal.
- [ ] Build the Nepali and English idea-intake flow.
- [ ] Define a structured product specification format.
- [ ] Build a basic web interface and AI model adapter.
- [ ] Generate a simple website from an approved specification.
- [ ] Add preview, testing, and conversational editing.
- [ ] Add secure project export and deployment guidance.

## Contributing

Read CONTRIBUTING.md, review the documents in docs/, and open an issue before making major changes. Keep the non-technical user experience central.

---

**ZERO CODE by ZERO AI**  
*Your idea deserves a way to become real.*
