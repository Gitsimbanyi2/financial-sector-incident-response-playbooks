# IRP-S09 — Deepfake executive or customer impersonation

| Field | Value |
|---|---|
| Playbook ID | IRP-S09 |
| Sectors | Banking, MFI, insurance, exchange, payments |
| Default severity | Critical if payment, claim, or credential action requested |
| Primary owner | IR Lead + Fraud + Finance/Claims/Treasury |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Voice or video request for urgent transfer, claim payout, credential reset, or confidential data
- Caller resists call-back on a known number
- Meeting participant asks staff to install software or share OTP
- Customer reports a call that sounded exactly like family or institution staff

## First 15 minutes

- STOP. Do not pay, reset, or disclose. End the call/meeting.
- Call back the known number from the internal directory, not the number that called
- Preserve recording, chat, email, and meeting logs
- Notify Fraud and IR Lead; warn other approvers

## Triage

- Was any payment, claim, or credential action already taken?
- Is the impersonated person an executive, customer, supplier, or regulator?

## Investigate

- Channel used; beneficiary details; related BEC emails; other staff contacted

## Contain

- Freeze pending payments/claims; block mule accounts; recall funds (IRP-S13)

## Recover

- Customer/executive communication via official channels only
- Update verification SOP if process failed

## Notify

- Law enforcement; regulator if material loss or operational impact
- Customer if their identity was cloned

## Evidence to collect

- Recordings, messages, transaction refs, call-back log, witness notes

## Close criteria

- Funds status known; staff re-briefed; tabletop action closed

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
