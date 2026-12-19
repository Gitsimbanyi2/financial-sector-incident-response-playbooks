# IRP-I03 — Broker, agent, or customer-portal compromise

| Field | Value |
|---|---|
| Playbook ID | IRP-I03 |
| Sectors | Insurers and intermediaries |
| Default severity | High |
| Primary owner | Digital + SOC + Intermediary management |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Broker/agent account issues policies or changes bank details anomalously
- Portal credential stuffing
- Unauthorized download of client lists

## First 15 minutes

- Disable portal account
- Hold pending issuances/payouts
- Preserve portal logs
- Notify intermediary manager

## Triage

- One agent vs platform vulnerability
- Customer data downloaded?

## Investigate

- Session history, issued policies, changed payees

## Contain

- Force MFA reset; invalidate sessions; freeze suspect policies

## Recover

- Re-verify affected policies with customers

## Notify

- DPO if client lists stolen; supervisor if material

## Evidence to collect

- Portal audit, policy list, download logs

## Close criteria

- Portal secured; affected policies confirmed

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
