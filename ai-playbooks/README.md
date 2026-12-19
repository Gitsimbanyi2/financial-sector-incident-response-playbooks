# AI-consumable incident response playbooks

Vendor-agnostic markdown that helps an AI assistant **guide** responders during financial-sector incidents.

> Safety: the assistant guides; it does not act autonomously. Containment, fund freeze, kill-switch, credential revocation, and customer/regulator notices always require explicit human confirmation.

## What these are

- A router (`ai-irp-core.md`) that maps incident keywords to a scenario
- One short scenario file per human playbook
- A template for adding new scenarios

These do **not** replace the human playbooks under `playbooks/`.

## How to load

1. Always load `ai-playbooks/ai-irp-core.md`.
2. Load the matching file under `ai-playbooks/scenarios/`.
3. Open the full human playbook for complete procedure.

| Tool | How |
|---|---|
| Cursor | Add a project rule that points to `ai-irp-core.md` |
| Generic LLM | Paste core + one scenario into the prompt |
| SOC runbook | Keep human playbooks as the system of record |

## Design

1. Plain markdown, vendor-agnostic
2. Router pattern to keep context small
3. Human confirmation for mutative actions
4. No live secrets or customer PII in prompts
