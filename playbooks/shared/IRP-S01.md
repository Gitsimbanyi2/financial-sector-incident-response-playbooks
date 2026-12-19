# IRP-S01 — Ransomware and destructive malware

| Field | Value |
|---|---|
| Playbook ID | IRP-S01 |
| Sectors | Banking, MFI, insurance, exchange, payments, pensions |
| Default severity | Critical |
| Primary owner | IR Lead + SOC + Infrastructure |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- EDR/SIEM alert for encryption, mass rename, or known ransomware behaviour
- Users report files unreadable or ransom notes on servers, file shares, or endpoints
- Backup jobs fail because backup repositories are encrypted or deleted
- Core banking, policy admin, trading, or payment systems become unavailable after a cyber event

## First 15 minutes

- Declare incident; start UTC+local timeline; open war-room on a channel the attacker cannot see
- Preserve evidence: do not reboot or wipe until snapshots/logs are captured
- Identify whether Tier-0 systems (core ledger, payments, trading, claims) are affected
- Isolate affected hosts from the network; keep power on if forensic capture is planned
- Protect backups: take backup systems offline from production identity if compromise is suspected
- Notify IR Lead, CISO, Head of IT, and business owners of affected channels

## Triage

- Scope: single host, file share, domain, or multiple business units
- Confirm whether encryption is still spreading
- Check backup integrity and last known-good restore point
- Look for data theft indicators (large outbound transfers before encryption)
- Classify customer-facing impact: branches, mobile, ATM, claims, trading, settlement

## Investigate

- Patient zero, initial access (phishing, VPN, exposed service, vendor)
- Accounts used, privilege escalation, lateral movement path
- Whether domain admin, backup admin, or payment admin credentials were used
- IOCs: hashes, IPs, domains, ransom note text, extension names
- Whether data was exfiltrated (double extortion)

## Contain

- Isolate infected segments; disable compromised accounts; reset privileged credentials from a clean admin path
- Block C2 at firewall/DNS; disable unused remote access
- Pause batch jobs that could spread encrypted files
- Do not pay ransom as a default; escalate to executive, legal, and regulator guidance

## Recover

- Restore from verified offline/immutable backups onto clean infrastructure
- Rebuild identity (AD/IdP) if domain compromise is confirmed
- Re-enable channels in stages: internal ops, then customer channels, then partners
- Monitor for reinfection for an agreed period (minimum 14–30 days)

## Notify

- Regulator if customer-facing operations are disrupted or material harm is likely
- Data protection authority if personal data was encrypted or stolen
- Law enforcement / national CSIRT as required
- Customers only after Legal/Compliance approval

## Evidence to collect

- SIEM/EDR exports, ransom notes, disk/memory captures if available
- Backup restore test results, account list, IOC list, timeline

## Close criteria

- Clean restore validated; no active IOC; credentials rotated; regulator reports filed
- Post-incident review within 14 days; playbook updated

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
