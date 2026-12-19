# Financial-sector incident response playbooks

Vendor-agnostic incident response playbooks for **banks, microfinance institutions, SACCOs, insurers, brokers, exchanges, CSDs, and payment institutions**.

Inspired by public IR playbook practice (structured human runbooks plus short AI-consumable guides). These files are **defensive SOPs**. They do not contain exploit steps.

## Why this repository exists

Financial institutions need playbooks that cover more than generic malware:

- money movement and recall
- deepfake and business-email compromise
- payment APIs and machine credentials
- KYC / account takeover
- insurance claims and health data
- market integrity, clearing, and settlement
- regulator, CSIRT, and data-protection notification

## Repository layout

```
playbooks/                 Human SOPs (system of record)
  shared/                  All financial institutions
  banking/                 Banks, MFIs, cards, mobile money
  insurance/               Insurers, brokers, TPAs
  exchange/                Exchanges, brokers, CSDs, CCPs
ai-playbooks/              Short AI-assistant guides + router
templates/                 Evidence pack, roster, tabletop, blank SOP
```

## Playbook catalogue

| Folder | Count | Focus |
|---|---|---|
| shared | 17 | Ransomware, breach, BEC, deepfake, API abuse, ATO, KYC, recall, AI abuse, notification |
| banking | 4 | Core ledger, wallets/USSD, cards/ATM, settlement messaging |
| insurance | 3 | Claims fraud, policyholder/health data, broker portals |
| exchange | 4 | Order injection, market data, clearing/settlement, member access |

Full index: [playbooks/README.md](playbooks/README.md)

## How to use

1. Copy the repo into the institution's controlled runbook store.
2. Fill `templates/contact-roster.md` and local regulator clocks in `IRP-S07`.
3. Link each playbook to SIEM/EDR use cases.
4. Run `templates/tabletop-scenarios.md` and keep the exercise report as evidence.
5. Optional: load `ai-playbooks/ai-irp-core.md` so an assistant can route incidents. Humans still approve containment.

## Safety and legal

- Preserve evidence before rebuild or wipe.
- Freeze, isolate, recall, kill-switch, and external notices need named human approval.
- Do not put live customer data, PINs, or secrets into public AI tools.
- Customise to local law before production use. Example clocks in the notification playbook are illustrative.

## Related public references

- NIST SP 800-61 incident handling lifecycle
- NCSA / financial-regulator advisories on AI-enabled fraud (institution-specific)
- SWIFT / card-scheme / market rulebooks where the institution is a participant

## Author

GITSIMBANYI Prosper — cybersecurity, SOC, and compliance practice.

## License

MIT
