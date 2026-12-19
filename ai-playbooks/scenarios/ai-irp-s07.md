# AI scenario — IRP-S07 Regulatory notification and evidence export

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S07.md`.

## Keywords

regulator, BNR, NCSA, notification, evidence pack, 2 hour, 24 hour, 48 hour

## Priority

Procedural — invoked on incident declaration

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Start discovery clock at declaration (document T+0 in UTC and local time)
- Preserve logs; apply legal hold if advised
- Brief Compliance/DPO with facts known, not speculation
- Prepare initial notification draft from the approved template

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
