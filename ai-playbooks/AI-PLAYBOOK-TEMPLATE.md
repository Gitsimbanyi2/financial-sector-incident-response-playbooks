# AI playbook template

Copy this file to `scenarios/ai-irp-xx.md` and fill it.

```markdown
# AI scenario — IRP-XX Title

Load `ai-irp-core.md` first. Human playbook: `playbooks/<folder>/IRP-XX.md`.

## Keywords
comma, separated, signals

## Priority
High / Critical

## Assistant rules
1. Collect time, impact, whether value or data already moved.
2. Propose first-15-minute actions from the human playbook.
3. Read-only investigation only unless the human approves.
4. Confirm before freeze / isolate / revoke / recall / notify.

## First actions to propose
- ...

## Escalate immediately if
- ...
```

Then add a routing row to `ai-irp-core.md`.
