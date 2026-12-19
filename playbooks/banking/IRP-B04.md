# IRP-B04 — Interbank and settlement messaging abuse

| Field | Value |
|---|---|
| Playbook ID | IRP-B04 |
| Sectors | Banks, payment system participants |
| Default severity | Critical |
| Primary owner | Treasury/Payments + IR Lead + SWIFT/RTGS operator liaison |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Payment message created outside normal workflow
- Operator session anomaly on settlement terminal
- Nostro break after unexpected outbound payment

## First 15 minutes

- Stop further releases; dual-control remaining queue
- Preserve messaging logs
- Call settlement operator and counterparties for recall

## Triage

- Which rail; value; destination; operator ID

## Investigate

- Terminal access, message creation path, malware on payment workstations

## Contain

- Disable operator; isolate payment VLAN if compromise suspected

## Recover

- Reconcile settlement; customer/counterparty communication

## Notify

- Central bank/payment system operator; regulator

## Evidence to collect

- Message copies, operator logs, recall requests

## Close criteria

- Settlement position restored; access recertified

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
