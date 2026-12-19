# IRP-E04 — Member-firm access and credential abuse

| Field | Value |
|---|---|
| Playbook ID | IRP-E04 |
| Sectors | Exchanges, CSDs, brokers |
| Default severity | High to Critical |
| Primary owner | Member services + SOC + Surveillance |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- FIX/API session from unexpected network
- Member reports stolen terminal credentials
- Sponsored-access client exceeds risk limits after login anomaly

## First 15 minutes

- Drop session; disable credentials
- Notify member firm
- Preserve session logs
- Check open orders

## Triage

- Member-side compromise vs exchange-side
- Open risk

## Investigate

- Session history, orders, IP allow-list

## Contain

- Cancel orders; require member to rotate credentials and re-attest controls

## Recover

- Re-enable after member confirmation and monitoring

## Notify

- Regulator if market abuse or material incident

## Evidence to collect

- Session logs, member notice, order list

## Close criteria

- Session restored; member attestation filed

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
