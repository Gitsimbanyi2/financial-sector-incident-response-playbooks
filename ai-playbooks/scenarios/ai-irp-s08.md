# AI scenario — IRP-S08 Phishing and business email compromise

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S08.md`.

## Keywords

phishing, BEC, fake invoice, CEO email, mailbox rule, payment redirect

## Priority

High (Critical if payment or credential theft succeeded)

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Quarantine the message; pull from other mailboxes if campaign
- If user clicked or entered credentials: go to IRP-S03
- If payment or bank-detail change requested: STOP and call back on a known number (IRP-S13)
- Preserve original headers and message

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
