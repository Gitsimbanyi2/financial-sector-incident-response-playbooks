# IRP-S11 — Customer account takeover

| Field | Value |
|---|---|
| Playbook ID | IRP-S11 |
| Sectors | Banking, MFI, insurance portals, broker portals, wallets |
| Default severity | High to Critical |
| Primary owner | Fraud + SOC + Channel owner |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Login from new device followed by beneficiary add and cash-out
- SIM-swap or number-port alert then SMS OTP use
- Password/MFA reset then profile change
- Customer reports lost phone or unauthorized transactions

## First 15 minutes

- Freeze the customer account / wallet / trading login
- Preserve auth and transaction logs
- Contact customer on a verified channel
- Hold pending withdrawals and new beneficiaries

## Triage

- Confirm customer vs fraudster currently in session
- Check recent SIM, device, email, and KYC changes

## Investigate

- Session IPs/devices; OTP delivery path; help-desk resets; linked mule accounts

## Contain

- Revoke sessions; reset credentials; reverse or recall funds where possible

## Recover

- Re-verify customer (step-up KYC); restore access; monitor 30 days

## Notify

- Customer; law enforcement if criminal; regulator if systemic control failure

## Evidence to collect

- Auth logs, device fingerprint, transaction list, customer statement

## Close criteria

- Customer restored; fraud case opened/closed; control gap ticketed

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
