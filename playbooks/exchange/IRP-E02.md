# IRP-E02 — Market-data feed tampering or outage

| Field | Value |
|---|---|
| Playbook ID | IRP-E02 |
| Sectors | Exchanges, data vendors, brokers |
| Default severity | High to Critical |
| Primary owner | Market data + SOC + Market Ops |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Prices diverge across feeds; sequence gaps; unauthorized feed change
- Subscribers report manipulated or missing data
- Feed credentials abused

## First 15 minutes

- Switch to backup feed if available
- Notify members of data status
- Preserve feed captures
- Do not publish unverified prices

## Triage

- Outage vs tampering vs vendor fault

## Investigate

- Feed path, credentials, vendor status, integrity checks

## Contain

- Disable compromised publisher; rotate feed credentials

## Recover

- Replay/correct data; member notice of official prices

## Notify

- Regulator if market integrity affected

## Evidence to collect

- Feed captures, checksums, vendor tickets

## Close criteria

- Official feed restored; subscribers notified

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
