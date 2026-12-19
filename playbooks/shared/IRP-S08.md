# IRP-S08 — Phishing and business email compromise

| Field | Value |
|---|---|
| Playbook ID | IRP-S08 |
| Sectors | All financial institutions |
| Default severity | High (Critical if payment or credential theft succeeded) |
| Primary owner | SOC + Email admin + Finance/Fraud |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- User reports suspicious email, or SEG/SIEM flags impersonation
- Finance receives request to change bank details or make urgent transfer
- Mailbox forwarding rule or impossible-travel login on a finance/executive mailbox
- Look-alike domain sending as the institution or a supplier

## First 15 minutes

- Quarantine the message; pull from other mailboxes if campaign
- If user clicked or entered credentials: go to IRP-S03
- If payment or bank-detail change requested: STOP and call back on a known number (IRP-S13)
- Preserve original headers and message

## Triage

- Who received it; who clicked; whether credentials or payment were involved
- Is this targeted BEC or bulk phishing?

## Investigate

- Sender infrastructure, look-alike domains, mailbox rules, OAuth grants
- Related payment or vendor-master changes

## Contain

- Reset credentials; remove malicious rules; block sender/domain; warn staff

## Recover

- Confirm no unauthorized payment left; restore mailbox integrity

## Notify

- Regulator/law enforcement if funds moved or customer data stolen
- Supplier if their identity was abused

## Evidence to collect

- Email headers, URLs, sandbox result, mailbox audit, payment records

## Close criteria

- Campaign contained; users briefed; DMARC/look-alike gaps ticketed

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
