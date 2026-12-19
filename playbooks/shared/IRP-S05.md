# IRP-S05 — Denial of service against digital channels

| Field | Value |
|---|---|
| Playbook ID | IRP-S05 |
| Sectors | Banking, MFI, insurance, exchange, payments |
| Default severity | High (Critical if payments, trading, or claims intake stop) |
| Primary owner | SOC + Network + Channel owners |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Customer channels unavailable: mobile, internet banking, USSD, broker portal, claims portal
- WAF/CDN/ISP reports volumetric or application-layer flood
- Core API latency spike with no internal change

## First 15 minutes

- Confirm whether this is attack, capacity, or failed change
- Engage ISP/CDN/WAF; enable agreed DDoS profile
- Notify channel owners and customer communication lead
- Protect back-end: rate-limit, geo/IP controls as pre-approved

## Triage

- Which channels and regions are affected; start time; customer impact
- Whether authentication or payment APIs are degraded
- Check for concurrent intrusion (DDoS as distraction)

## Investigate

- Attack type and sources; upstream provider status; internal capacity metrics

## Contain

- Scrubbing, WAF rules, temporary channel limits; keep status page accurate

## Recover

- Gradual restore; reconcile transactions that timed out; customer notice if needed

## Notify

- Regulator if customer-facing operations disrupted beyond threshold
- Partners if settlement or switching affected

## Evidence to collect

- Traffic graphs, WAF logs, provider tickets, customer impact numbers

## Close criteria

- Channels stable; backlog cleared; post-incident capacity review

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
