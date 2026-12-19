# IRP-E01 — Unauthorized trading or order injection

| Field | Value |
|---|---|
| Playbook ID | IRP-E01 |
| Sectors | Exchanges, brokers, CSDs, investment firms |
| Default severity | Critical |
| Primary owner | Market operations + IR Lead + Surveillance |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Orders entered without client instruction or outside mandate
- Trading terminal or API key used from unknown source
- Surveillance alert for spoofing-like or runaway algo behaviour after a cyber signal

## First 15 minutes

- Kill switch / cancel open orders per market rules
- Disable suspect session/API key
- Preserve order and session logs
- Notify Market Ops and IR Lead

## Triage

- Member vs exchange system; client impact; market integrity impact

## Investigate

- Order path, user/API, algo parameters, related account compromise

## Contain

- Suspend member/session; bust or adjust trades per rulebook

## Recover

- Restore orderly market; client compensation per rules

## Notify

- Market regulator; members; CSD if settlement affected

## Evidence to collect

- Order logs, session logs, surveillance alerts, kill-switch record

## Close criteria

- Market integrity restored; member access recertified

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
