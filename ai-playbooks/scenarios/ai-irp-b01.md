# AI scenario — IRP-B01 Unauthorized core-banking transfer or ledger manipulation

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/banking/IRP-B01.md`.

## Keywords

core banking, unauthorized transfer, ledger, suspense account, teller override

## Priority

Critical

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Freeze affected accounts and batch jobs
- Preserve core audit trail
- Notify Fraud, Finance, IR Lead
- Start recall if funds left the institution

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
