# IRP-B03 — Card, ATM, and POS switch compromise

| Field | Value |
|---|---|
| Playbook ID | IRP-B03 |
| Sectors | Banks, card issuers/acquirers, switch operators |
| Default severity | Critical |
| Primary owner | Card operations + SOC + Switch owner |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- ATM cash-out spike, jackpotting indicators, or switch authorization flood
- BIN attack / card testing
- POS malware or terminal compromise report

## First 15 minutes

- Notify card ops and switch; consider stand-in limits
- Preserve switch and ATM journals
- Hotlist affected cards/terminals if confirmed

## Triage

- Issuer vs acquirer vs switch
- Geographic cluster

## Investigate

- Terminal IDs, merchant, authorization logs, camera if ATM

## Contain

- Block terminals/BINs as needed; lower limits; disable compromised keys if HSM process requires

## Recover

- Re-issue cards; merchant remediation; scheme notification

## Notify

- Card scheme; regulator; law enforcement

## Evidence to collect

- Switch logs, ATM journals, hotlist, scheme case ID

## Close criteria

- Fraud stopped; cards replaced; scheme case updated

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
