# IRP-I02 — Policyholder and health-data breach

| Field | Value |
|---|---|
| Playbook ID | IRP-I02 |
| Sectors | Insurers, HMOs, brokers, TPAs |
| Default severity | Critical if health or identity data |
| Primary owner | DPO + IR Lead + Claims/Underwriting |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Medical reports, ID copies, or beneficiary data exposed
- Broker mailbox compromise with policy schedules
- TPA notifies breach of shared claims data

## First 15 minutes

- Contain share/mailbox
- Classify data (health is special category)
- Notify DPO and IR Lead
- Legal hold

## Triage

- Volume, sensitivity, whether data left the institution

## Investigate

- Access path, vendor involvement, onward sharing

## Contain

- Revoke access; notify processors; monitor fraud on affected identities

## Recover

- Reissue documents if needed; customer protection advice

## Notify

- Data protection authority; insurance supervisor if required; data subjects

## Evidence to collect

- Access logs, data inventory, notification drafts

## Close criteria

- Notifications complete; residual risk accepted by DPO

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
