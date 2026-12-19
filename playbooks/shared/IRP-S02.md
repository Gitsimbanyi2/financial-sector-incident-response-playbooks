# IRP-S02 — Personal data and customer information breach

| Field | Value |
|---|---|
| Playbook ID | IRP-S02 |
| Sectors | All financial institutions |
| Default severity | High to Critical |
| Primary owner | IR Lead + DPO + Compliance |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Unauthorized access to customer, member, policyholder, or investor records
- Database dump, mis-sent file, public bucket, lost device, or insider export
- Vendor notifies that shared customer data was exposed
- Dark-web or partner alert naming the institution and customer fields

## First 15 minutes

- Contain the leak path (disable account, take share offline, revoke token) without destroying logs
- Identify data types: identity, contact, account, biometrics, health (insurance), transactions
- Start legal hold on relevant logs and mailboxes
- Notify DPO, IR Lead, Compliance, and Legal

## Triage

- Confirm whether data left the institution or was only exposed internally
- Estimate number of data subjects and sensitivity
- Check if authentication secrets (passwords, PINs, OTPs, API keys) were included
- Determine if notification clocks have started

## Investigate

- Who accessed what, from where, and for how long
- Whether data was downloaded, emailed, printed, or synced to personal cloud/AI tools
- Root cause: access control, misconfiguration, phishing, vendor, lost media

## Contain

- Revoke access; rotate exposed secrets; force password/MFA reset if credentials leaked
- Request takedown of public copies; notify processors/vendors
- Increase monitoring on affected accounts and fraud queues

## Recover

- Fix the control gap; re-scan for residual copies
- Offer customer protective measures if identity or payment data was exposed

## Notify

- Data protection authority within the legal clock (example: NCSA 48h notify / 72h detailed report)
- Financial regulator if operations or customer trust are materially affected
- Affected customers when required by law or regulator

## Evidence to collect

- Access logs, DLP alerts, file hashes, sample of exposed fields (minimised), notification drafts

## Close criteria

- Authority notified; residual copies removed; DPO sign-off; lessons learned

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
