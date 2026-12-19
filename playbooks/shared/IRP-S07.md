# IRP-S07 — Regulatory notification and evidence export

| Field | Value |
|---|---|
| Playbook ID | IRP-S07 |
| Sectors | All regulated financial institutions |
| Default severity | Procedural — invoked on incident declaration |
| Primary owner | IR Lead + Compliance + DPO + Legal |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- IR Lead declares a reportable cyber, fraud, or personal-data incident
- Customer-facing operations disrupted or material harm likely
- Personal data breach confirmed or reasonably suspected

## First 15 minutes

- Start discovery clock at declaration (document T+0 in UTC and local time)
- Preserve logs; apply legal hold if advised
- Brief Compliance/DPO with facts known, not speculation
- Prepare initial notification draft from the approved template

## Triage

- Which clocks apply: financial regulator, data protection authority, CSIRT, law enforcement, exchange/self-regulator
- Example Rwanda clocks: BNR 2h initial / 24h full report; NCSA 48h / 72h; RIB 166; Rw-CSIRT
- Other jurisdictions: replace with local law before go-live

## Investigate

- Build the 24-hour evidence pack: timeline, systems, accounts, detection, actions, impact, IOCs

## Contain

- Continue technical containment in parallel; reporting does not wait for full root cause

## Recover

- Submit follow-up reports; keep regulator updated on recovery

## Notify

- Use trusted devices and accounts; do not report from a possibly compromised mailbox

## Evidence to collect

- Notification copies, timestamps, evidence pack checksums, chain of custody

## Close criteria

- Initial and follow-up reports archived; case linked in ITSM; PIR scheduled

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
