# IRP-S17 — Network, firewall, and payment-infrastructure change

| Field | Value |
|---|---|
| Playbook ID | IRP-S17 |
| Sectors | All financial institutions |
| Default severity | High to Critical |
| Primary owner | SOC + Network + IR Lead |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Firewall/VPN/router config change without ticket
- Admin login from non-management network
- New rule exposing core, payment, or trading systems

## First 15 minutes

- Identify device, admin, source, change summary
- Match to change ticket
- If risky exposure: page Network on-call

## Triage

- Approved maintenance vs incident
- Does the change open inbound access to Tier-0?

## Investigate

- Config diff vs last backup; related auth anomalies

## Contain

- Rollback or emergency ACL; rotate admin credentials if compromise suspected

## Recover

- Verify production paths; monitor for follow-on intrusion

## Notify

- IR Lead if core exposure or suspected breach

## Evidence to collect

- Syslog, config diff, ticket

## Close criteria

- Config verified; unauthorized change reverted

## Related playbooks

- Regulatory clocks and evidence pack: `IRP-S07`
- Fund freeze / recall: `IRP-S13`
- Account or credential compromise: `IRP-S03`

## Customisation checklist

- [ ] Replace roles with named posts and 24/7 contacts
- [ ] Insert local regulator names and legal clocks
- [ ] Link SIEM/EDR rule IDs and dashboards
- [ ] Attach partner recall contacts (banks, MMOs, CSDs, TPAs)
- [ ] Obtain CISO / Compliance / business-owner approval
