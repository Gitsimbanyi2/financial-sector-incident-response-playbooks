# IRP-S14 — Brand impersonation and look-alike domains

| Field | Value |
|---|---|
| Playbook ID | IRP-S14 |
| Sectors | All financial institutions |
| Default severity | High |
| Primary owner | SOC + Communications + Fraud + Legal |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Look-alike domain, fake mobile app, or fake social profile using the institution brand
- Customers report a site asking for PIN/OTP
- DMARC reports show spoofing of institutional domains

## First 15 minutes

- Confirm the asset is not official
- Preserve URLs, screenshots, WHOIS, and sample messages
- Warn customers via official channels if active theft is occurring

## Triage

- Is credential/PIN theft live? Are staff also targeted?

## Investigate

- Host, registrar, related domains, payment destinations, malware in fake apps

## Contain

- Takedown request to registrar/host/app store; block domain on proxy/DNS; DMARC enforcement

## Recover

- Monitor for re-registration; customer support script for victims

## Notify

- CSIRT; law enforcement; app stores; customers if needed

## Evidence to collect

- Screenshots, URLs, takedown tickets, customer complaint count

## Close criteria

- Asset down or blocked; monitoring in place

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
