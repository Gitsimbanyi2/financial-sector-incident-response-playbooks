# AI scenario — IRP-S05 Denial of service against digital channels

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/shared/IRP-S05.md`.

## Keywords

DDoS, outage, mobile app down, USSD down, trading halt, website flood

## Priority

High (Critical if payments, trading, or claims intake stop)

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

- Confirm whether this is attack, capacity, or failed change
- Engage ISP/CDN/WAF; enable agreed DDoS profile
- Notify channel owners and customer communication lead
- Protect back-end: rate-limit, geo/IP controls as pre-approved

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
