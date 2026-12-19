# IRP-S10 — Payment API and machine-credential abuse

| Field | Value |
|---|---|
| Playbook ID | IRP-S10 |
| Sectors | Banking, MFI, payments, exchange settlement, insurance payouts |
| Default severity | Critical |
| Primary owner | SOC + Payments/Settlement + API owner + IR Lead |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Service account starts disbursing at unusual volume or outside hours
- Burst of small test transfers followed by larger ones
- New API key, unexpected source IP, or failed auth spike on payment APIs
- Sudden rise in integration errors or replayed requests

## First 15 minutes

- IR Lead + Payments: restrict or pause the affected integration
- Preserve API gateway, app, and ledger logs
- Identify which machine credential and which products are in use
- Start fraud recall for any unauthorized payouts

## Triage

- Is this a runaway job, partner error, or abuse?
- Weekend/holiday? Incomplete previous fix?

## Investigate

- Credential inventory, last rotation, source IPs, idempotency/replay, beneficiary cluster
- Whether test and production keys were mixed

## Contain

- Revoke/rotate keys; block source; lower velocity limits; require dual approval for residual traffic

## Recover

- Reconcile ledger vs partner; re-enable with new credentials and monitoring
- Retest the fix; hunt for leftover access

## Notify

- Regulator if unauthorized funds moved or customer channels disrupted
- Partner banks/MMOs for recall

## Evidence to collect

- API logs, key IDs (not secrets), transaction list, reconciliation, rotation record

## Close criteria

- Unauthorized flow stopped; ledger balanced; credential hygiene restored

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
