# IRP-E03 — Clearing and settlement cyber disruption

| Field | Value |
|---|---|
| Playbook ID | IRP-E03 |
| Sectors | Exchanges, CSDs, CCPs, custodians |
| Default severity | Critical |
| Primary owner | Clearing/Settlement + IR Lead + Treasury |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Settlement batch fails after cyber event
- CSD/CCP connectivity loss with suspected intrusion
- Unauthorized settlement instruction

## First 15 minutes

- Pause settlement release if integrity in doubt
- Preserve CSD/CCP messages
- Notify participants of status
- Start IR and regulatory clocks

## Triage

- Availability vs integrity
- Which cycle and members

## Investigate

- Instruction origin, operator access, interface malware

## Contain

- Hold unmatched instructions; dual-control restart

## Recover

- Reconcile positions; complete cycle under heightened control

## Notify

- Market regulator; central bank if cash leg affected; participants

## Evidence to collect

- Settlement files, operator logs, reconciliation

## Close criteria

- Positions matched; cycle complete; PIR done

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
