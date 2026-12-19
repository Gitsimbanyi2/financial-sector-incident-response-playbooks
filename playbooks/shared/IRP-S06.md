# IRP-S06 — Third-party and vendor cyber incident

| Field | Value |
|---|---|
| Playbook ID | IRP-S06 |
| Sectors | All financial institutions |
| Default severity | High to Critical |
| Primary owner | IR Lead + Vendor manager + Procurement + DPO |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Vendor notifies breach, ransomware, or outage affecting the institution
- Shared integration starts failing or sending anomalous traffic
- News or CSIRT alert names a critical supplier (core, switch, KYC, SMS, cloud, claims TPA)

## First 15 minutes

- Confirm contract notice path and vendor IR contact
- Identify data and services shared with the vendor
- Decide whether to pause the integration
- Preserve local logs of the vendor connection

## Triage

- Is customer data, payments, or availability affected?
- Are credentials or API keys with the vendor at risk?

## Investigate

- Vendor timeline, IOCs, whether other clients are affected
- Local evidence of misuse of the integration

## Contain

- Rotate shared keys; restrict vendor VPN; failover to alternate provider if available

## Recover

- Re-enable only after vendor attestation and local validation
- Update vendor risk rating

## Notify

- Regulator if the institution's operations or customer data are affected
- DPA if personal data processed by vendor is breached

## Evidence to collect

- Vendor notice, contract SLA, local integration logs, key rotation record

## Close criteria

- Service restored; residual risk accepted or vendor exited; register updated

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
