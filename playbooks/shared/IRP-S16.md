# IRP-S16 — Core system integrity and unauthorized change

| Field | Value |
|---|---|
| Playbook ID | IRP-S16 |
| Sectors | Banking core, policy admin, trading engine, payment switch |
| Default severity | Critical |
| Primary owner | SOC + Application owner + Change manager |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- File integrity alert on production binaries, configs, or DB settings
- Unauthorized deployment or parameter change affecting balances, premiums, or orders
- Checksum mismatch vs golden image

## First 15 minutes

- Record path, hash, user, process, time
- Check change calendar for approved work
- If no ticket on Tier-0: escalate IR Lead immediately
- Do not revert blindly on production without owner approval

## Triage

- Approved change vs incident
- Could balances, orders, or claims be affected?

## Investigate

- Who changed it; other FIM events; related logins; supply-chain angle

## Contain

- Isolate if tampering continues; freeze related batch jobs if integrity is in doubt

## Recover

- Restore known-good; reconcile business data; re-baseline FIM

## Notify

- Regulator if integrity of customer funds or market records is in doubt

## Evidence to collect

- FIM alert, hashes, change ticket, auth logs

## Close criteria

- Integrity restored or change authorized; owner sign-off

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
