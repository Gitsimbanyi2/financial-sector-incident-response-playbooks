# IRP-S03 — Credential and privileged account compromise

| Field | Value |
|---|---|
| Playbook ID | IRP-S03 |
| Sectors | All financial institutions |
| Default severity | High (Critical if payment, trading, or domain admin) |
| Primary owner | SOC Tier 2 + Identity + IR Lead |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Successful login after brute force or password spray
- Impossible travel, new device, or MFA reset on a privileged or finance account
- Help desk reports a caller seeking password/MFA reset without verification
- Leaked credential alert naming staff or service accounts

## First 15 minutes

- Disable or lock the account; revoke sessions and tokens
- Preserve auth logs for the account and source IPs
- Check whether the account can move money, change beneficiaries, or administer systems
- Notify IR Lead if privileged, finance, trading, or payment admin

## Triage

- Classify account: customer, staff, finance, admin, service, vendor
- Confirm whether login succeeded and what was done after login
- Check same source against other accounts (spray vs targeted)

## Investigate

- Mailbox rules, new MFA devices, new API keys, new beneficiaries
- Lateral movement from the compromised identity
- Help-desk ticket history for social-engineering resets

## Contain

- Reset credentials; re-enrol MFA with phishing-resistant method where possible
- Block source IPs; review recent approvals made by the account
- If finance/admin: freeze pending payments or orders pending review

## Recover

- Restore legitimate access after identity proofing
- Hunt for persistence: new accounts, keys, forwarding rules

## Notify

- Regulator if unauthorized transactions or material system access occurred
- Customer if their account was taken over

## Evidence to collect

- Auth logs, MFA change logs, session list, actions performed, help-desk recordings

## Close criteria

- Account secured; unauthorized actions reversed or escalated to fraud; monitoring heightened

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
