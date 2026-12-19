# AI scenario — IRP-S09 Deepfake executive or customer impersonation

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S09.md`.

## Keywords

deepfake, voice clone, video call, fake CEO, impersonation, WhatsApp executive

## Priority

Critical if payment, claim, or credential action requested

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- STOP. Do not pay, reset, or disclose. End the call/meeting.
- Call back the known number from the internal directory, not the number that called
- Preserve recording, chat, email, and meeting logs
- Notify Fraud and IR Lead; warn other approvers

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
