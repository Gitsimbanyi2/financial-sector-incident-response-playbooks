# IRP-S04 — Insider threat and unauthorized transaction

| Field | Value |
|---|---|
| Playbook ID | IRP-S04 |
| Sectors | All financial institutions |
| Default severity | High to Critical |
| Primary owner | IR Lead + Fraud + HR + Internal Audit |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Staff or contractor initiates transfers, claims, or trades outside role or limit
- Maker-checker bypass, shared credentials, or after-hours privileged activity
- Whistle-blower or reconciliation break pointing to internal actor
- Mass export of customer data by an employee

## First 15 minutes

- Do not alert the suspected insider on monitored channels
- Preserve logs, CCTV if relevant, and transaction records
- IR Lead + Fraud + HR decide whether to suspend access
- Protect customers: hold pending high-risk transactions

## Triage

- Confirm policy breach vs operational error
- Identify accounts, amounts, and customers affected
- Check collusion indicators (same device, same beneficiary cluster)

## Investigate

- Full activity timeline for the user and related accounts
- Compare to approved limits, leave records, and change tickets
- Interview only under HR/Legal process

## Contain

- Suspend access; recover funds where possible; freeze mule accounts
- Rotate shared secrets the person knew

## Recover

- Reconcile ledgers; notify affected customers per Legal; disciplinary/legal process

## Notify

- Regulator and law enforcement when fraud or material loss is confirmed
- Board/Audit committee per policy

## Evidence to collect

- Transaction logs, access logs, approval records, HR case file reference

## Close criteria

- Funds position known; control gap closed; case handed to HR/Legal/law enforcement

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
