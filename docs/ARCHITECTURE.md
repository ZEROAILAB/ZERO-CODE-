# ZERO CODE: Architecture

## Reference architecture

![ZERO CODE system architecture](../assets/zero-code-system-architecture.svg)

The diagram is a logical reference design. It separates client interaction, request control, intent understanding, specification, generation, isolated execution, persistence, and operations. It does not imply that these services are already implemented or deployed.

```mermaid
flowchart TD
    A[Builder interface] --> B[Application API]
    B --> C[Conversation orchestrator]
    C --> D[Structured product brief]
    C --> E[AI model adapter]
    D --> F[Template and code generation]
    E --> F
    F --> G[Isolated preview and tests]
    G --> H[User review and approval]
    H --> I[Export or deployment guide]
```

## Component responsibilities

| Layer | Responsibility |
|---|---|
| Builder interface | Collect requests, show questions, previews, and approvals |
| Application API | Validate requests, authenticate users, enforce quotas |
| Conversation orchestrator | Manage multi-step interactions and workflow state |
| Product specification | Store structured requirements, constraints, and acceptance criteria |
| Model adapter | Isolate provider-specific model interfaces |
| Generation service | Combine approved specifications, templates, and model-assisted code |
| Sandbox | Build and test generated projects in a restricted environment |
| Persistence | Store project metadata, versions, and job state |
| Operations | Manage secrets, logs, metrics, and audit events |

## Design principles
- Keep model providers behind an adapter interface.
- Store a structured product specification, not just a chat transcript.
- Generate from approved specifications and known templates.
- Treat generated code as untrusted input.
- Isolate previews from production systems and user data.
- Make export possible so users are not locked into the platform.

## Suggested initial stack
These are proposals to validate, not final decisions:
- Frontend: Next.js or another accessible web framework
- Backend: Python with FastAPI
- Data: PostgreSQL
- Background jobs: a queue worker for generation and testing
- Model access: provider-neutral adapter
- Preview: isolated containers with strict CPU, memory, network, and time limits

## Main workflow
1. Capture the idea and user goals.
2. Ask only necessary clarifying questions.
3. Produce a structured product brief.
4. Ask the user to approve the brief.
5. Generate a project from templates and model-assisted code.
6. Run static checks and tests in isolation.
7. Present a preview and explain known limitations.
8. Export or deploy only after explicit approval.
