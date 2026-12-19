# AI scenario — IRP-S03 Credential and privileged account compromise

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S03.md`.

## Keywords

stolen password, MFA fatigue, privileged account, VPN login, admin takeover

## Priority

High (Critical if payment, trading, or domain admin)

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Disable or lock the account; revoke sessions and tokens
- Preserve auth logs for the account and source IPs
- Check whether the account can move money, change beneficiaries, or administer systems
- Notify IR Lead if privileged, finance, trading, or payment admin

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
