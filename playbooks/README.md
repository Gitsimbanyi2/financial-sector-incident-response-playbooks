# Human incident-response playbooks

These are fill-in SOPs for banks, microfinance institutions, insurers, exchanges, brokers, CSDs, payment providers, and similar regulated institutions.

Standard flow: **Trigger → First 15 minutes → Triage → Investigate → Contain → Recover → Notify → Evidence → Close**.

| ID | Title | Folder | Severity | File |
|---|---|---|---|---|
| IRP-S01 | Ransomware and destructive malware | shared | Critical | `shared/IRP-S01.md` |
| IRP-S02 | Personal data and customer information breach | shared | High to Critical | `shared/IRP-S02.md` |
| IRP-S03 | Credential and privileged account compromise | shared | High (Critical if payment, trading, or domain admin) | `shared/IRP-S03.md` |
| IRP-S04 | Insider threat and unauthorized transaction | shared | High to Critical | `shared/IRP-S04.md` |
| IRP-S05 | Denial of service against digital channels | shared | High (Critical if payments, trading, or claims intake stop) | `shared/IRP-S05.md` |
| IRP-S06 | Third-party and vendor cyber incident | shared | High to Critical | `shared/IRP-S06.md` |
| IRP-S07 | Regulatory notification and evidence export | shared | Procedural — invoked on incident declaration | `shared/IRP-S07.md` |
| IRP-S08 | Phishing and business email compromise | shared | High (Critical if payment or credential theft succeeded) | `shared/IRP-S08.md` |
| IRP-S09 | Deepfake executive or customer impersonation | shared | Critical if payment, claim, or credential action requested | `shared/IRP-S09.md` |
| IRP-S10 | Payment API and machine-credential abuse | shared | Critical | `shared/IRP-S10.md` |
| IRP-S11 | Customer account takeover | shared | High to Critical | `shared/IRP-S11.md` |
| IRP-S12 | Synthetic identity and KYC injection fraud | shared | High | `shared/IRP-S12.md` |
| IRP-S13 | Fraud recall and emergency fund freeze | shared | Critical — time-sensitive | `shared/IRP-S13.md` |
| IRP-S14 | Brand impersonation and look-alike domains | shared | High | `shared/IRP-S14.md` |
| IRP-S15 | AI tool, agent, and AI-credential abuse | shared | High to Critical | `shared/IRP-S15.md` |
| IRP-S16 | Core system integrity and unauthorized change | shared | Critical | `shared/IRP-S16.md` |
| IRP-S17 | Network, firewall, and payment-infrastructure change | shared | High to Critical | `shared/IRP-S17.md` |
| IRP-B01 | Unauthorized core-banking transfer or ledger manipulation | banking | Critical | `banking/IRP-B01.md` |
| IRP-B02 | Mobile money, USSD, and wallet fraud incident | banking | High to Critical | `banking/IRP-B02.md` |
| IRP-B03 | Card, ATM, and POS switch compromise | banking | Critical | `banking/IRP-B03.md` |
| IRP-B04 | Interbank and settlement messaging abuse | banking | Critical | `banking/IRP-B04.md` |
| IRP-I01 | Claims fraud including deepfake and forged documents | insurance | High to Critical | `insurance/IRP-I01.md` |
| IRP-I02 | Policyholder and health-data breach | insurance | Critical if health or identity data | `insurance/IRP-I02.md` |
| IRP-I03 | Broker, agent, or customer-portal compromise | insurance | High | `insurance/IRP-I03.md` |
| IRP-E01 | Unauthorized trading or order injection | exchange | Critical | `exchange/IRP-E01.md` |
| IRP-E02 | Market-data feed tampering or outage | exchange | High to Critical | `exchange/IRP-E02.md` |
| IRP-E03 | Clearing and settlement cyber disruption | exchange | Critical | `exchange/IRP-E03.md` |
| IRP-E04 | Member-firm access and credential abuse | exchange | High to Critical | `exchange/IRP-E04.md` |

## Folders

- `shared/` — needed by every financial institution
- `banking/` — banks, MFIs, SACCOs, card and mobile-money operators
- `insurance/` — insurers, brokers, TPAs
- `exchange/` — exchanges, brokers, CSDs, CCPs

Customise names, clocks, and contacts before using in production. Do not paste live customer data into public AI tools.
