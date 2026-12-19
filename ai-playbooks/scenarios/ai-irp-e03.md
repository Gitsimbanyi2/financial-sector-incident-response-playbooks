# AI scenario — IRP-E03 Clearing and settlement cyber disruption

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/exchange/IRP-E03.md`.

## Keywords

clearing, settlement, CSD, CCP, failed settlement, custody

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

- Pause settlement release if integrity in doubt
- Preserve CSD/CCP messages
- Notify participants of status
- Start IR and regulatory clocks

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
