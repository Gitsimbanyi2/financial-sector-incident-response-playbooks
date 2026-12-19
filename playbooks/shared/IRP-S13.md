# IRP-S13 — Fraud recall and emergency fund freeze

| Field | Value |
|---|---|
| Playbook ID | IRP-S13 |
| Sectors | Banking, MFI, payments, insurance payouts, broker withdrawals |
| Default severity | Critical — time-sensitive |
| Primary owner | Fraud + Payments/Treasury + IR Lead |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Confirmed or strongly suspected unauthorized payment, claim, or withdrawal
- Deepfake/BEC payment released
- API abuse payout in progress

## First 15 minutes

- Stop further payments on the affected channel/account
- Call pre-agreed recall contacts at beneficiary bank, MMO, or broker
- Record transaction references, amounts, timestamps, beneficiaries
- Notify IR Lead and Compliance

## Triage

- Funds still in-house, in clearing, or withdrawn?
- Internal vs external beneficiary?

## Investigate

- Full payment chain; related accounts; whether credentials or process failed

## Contain

- Freeze mule/beneficiary accounts per partner process; block device/user

## Recover

- Credit customer per policy after investigation; reconcile nostro/settlement

## Notify

- Regulator if material; law enforcement; customer

## Evidence to collect

- Payment messages, recall requests, partner acknowledgements, ledger entries

## Close criteria

- Recall outcome documented; customer treated per policy; control fix assigned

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
