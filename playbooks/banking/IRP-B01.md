# IRP-B01 — Unauthorized core-banking transfer or ledger manipulation

| Field | Value |
|---|---|
| Playbook ID | IRP-B01 |
| Sectors | Banks, MFIs, SACCOs, payment banks |
| Default severity | Critical |
| Primary owner | IR Lead + Core banking owner + Fraud + Finance |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Transfers posted outside channel, limit, or maker-checker
- Suspense/GL movement with no business owner
- Balance change without matching customer instruction

## First 15 minutes

- Freeze affected accounts and batch jobs
- Preserve core audit trail
- Notify Fraud, Finance, IR Lead
- Start recall if funds left the institution

## Triage

- Channel: branch, mobile, API, DB, insider
- Amount, count, customers

## Investigate

- User IDs, terminal, SQL/admin activity, interface files

## Contain

- Disable suspect users; stop interface; dual-control remaining high-value posts

## Recover

- Reverse or reclassify entries under Finance control; customer communication

## Notify

- Regulator if material loss or integrity doubt
- Law enforcement

## Evidence to collect

- Core audit logs, vouchers, interface files, reconciliation

## Close criteria

- Ledger balanced; customers treated; control gap closed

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
