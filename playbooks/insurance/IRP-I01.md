# IRP-I01 — Claims fraud including deepfake and forged documents

| Field | Value |
|---|---|
| Playbook ID | IRP-I01 |
| Sectors | Insurers, reinsurers, TPAs, brokers |
| Default severity | High to Critical |
| Primary owner | Claims + Fraud + IR Lead |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Claim documents fail forensic checks or reuse across policies
- Deepfake video/voice supporting a claim
- Provider/TPA billing spike or ghost beneficiaries
- Payout requested to a newly changed bank account

## First 15 minutes

- Hold payout
- Preserve claim file and originals
- Call back provider/claimant on known numbers
- Notify Claims fraud lead

## Triage

- Single claim vs ring; life/health/motor/property
- Bank-detail change?

## Investigate

- Document hashes, device, provider history, previous claims, payment destination

## Contain

- Freeze related claims; suspend suspect provider; recall if paid

## Recover

- Adjust genuine claims; update fraud rules

## Notify

- Law enforcement; insurance supervisor if material or systemic
- Reinsurer if treaty requires

## Evidence to collect

- Claim file, media, payment refs, investigator notes

## Close criteria

- Claim decision recorded; recoveries pursued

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
