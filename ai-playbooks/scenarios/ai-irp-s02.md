# AI scenario — IRP-S02 Personal data and customer information breach

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S02.md`.

## Keywords

data breach, PII, KYC leak, customer dump, database export, privacy

## Priority

High to Critical

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Contain the leak path (disable account, take share offline, revoke token) without destroying logs
- Identify data types: identity, contact, account, biometrics, health (insurance), transactions
- Start legal hold on relevant logs and mailboxes
- Notify DPO, IR Lead, Compliance, and Legal

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
