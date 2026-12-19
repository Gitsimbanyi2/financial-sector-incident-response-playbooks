# IRP-B02 — Mobile money, USSD, and wallet fraud incident

| Field | Value |
|---|---|
| Playbook ID | IRP-B02 |
| Sectors | Banks, MFIs, MMOs, wallet providers |
| Default severity | High to Critical |
| Primary owner | Fraud + Wallet/USSD owner + SOC |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Burst of wallet cash-outs after SIM or device change
- Agent till drain; USSD session anomaly
- Customer reports PIN compromise

## First 15 minutes

- Freeze wallet/agent till
- Preserve USSD/app/MMO logs
- Contact customer/agent on verified channel
- Request MMO hold if funds in flight

## Triage

- Customer, agent, or insider pattern
- SIM-swap correlation

## Investigate

- MSISDN changes, device IDs, agent hierarchy, mule numbers

## Contain

- Block MSISDN/device; suspend agent; recall

## Recover

- Restore genuine customer; settle agent dispute per process

## Notify

- MMO partner; law enforcement; regulator if systemic

## Evidence to collect

- USSD/app logs, MMO refs, agent records

## Close criteria

- Funds position known; fraud case closed or escalated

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
