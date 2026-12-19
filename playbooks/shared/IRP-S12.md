# IRP-S12 — Synthetic identity and KYC injection fraud

| Field | Value |
|---|---|
| Playbook ID | IRP-S12 |
| Sectors | Banking, MFI, insurance onboarding, broker onboarding, wallets |
| Default severity | High |
| Primary owner | Fraud + Digital onboarding + Compliance/KYC |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Onboarding or recovery shows liveness/injection/emulator alerts
- Same face, device, or document reused across many applications
- Document inconsistencies vs authoritative registers
- Loan, policy, or brokerage account opened then immediately cashed out

## First 15 minutes

- Hold the application / freeze the new account
- Preserve capture artefacts, device data, and vendor KYC scores
- Do not tip off the applicant beyond standard pending status

## Triage

- Single case vs cluster; vendor SDK vs API-only flow
- Any funds already disbursed?

## Investigate

- Device, IP, face cluster, document hashes, introducer/agent, payout destination

## Contain

- Block device/face/document; freeze related accounts; recall funds

## Recover

- Enhanced due diligence; update vendor rules; re-verify similar recent onboardings

## Notify

- FIU/AML as required; law enforcement; KYC vendor

## Evidence to collect

- KYC case file, vendor report, cluster graph, transaction trail

## Close criteria

- Case decision recorded; SAR/STR if required; onboarding control updated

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
