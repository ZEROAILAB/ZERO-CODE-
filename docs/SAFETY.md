# Safety Principles

## Trust boundaries

![ZERO CODE security model](../assets/zero-code-security-model.svg)

The diagram describes intended boundaries between the user's workspace, the platform control plane, and the isolated code-execution environment. It is a design target, not a security certification.

ZERO CODE is intended for people who may not understand the technical consequences of generated software. The product must make risks visible.

- Never execute generated code on the host system or production infrastructure without isolation.
- Use sandboxing, resource limits, and restricted network access for previews.
- Require explicit confirmation for publishing, deleting, overwriting, payments, and external integrations.
- Do not request passwords, private keys, or payment credentials in conversational prompts.
- Store secrets using environment variables or a secrets manager.
- Minimise personal data collection and explain why each field is needed.
- Provide clear warnings when code has not been security-reviewed.
- Preserve user ownership through project export and clear data-deletion controls.
