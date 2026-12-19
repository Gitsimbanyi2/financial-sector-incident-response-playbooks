# -*- coding: utf-8 -*-
"""Generate the financial-sector IR playbook repository."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PLAYBOOKS = []


def pb(**kwargs):
    PLAYBOOKS.append(kwargs)


# ---------------------------------------------------------------------------
# Shared / all regulated financial institutions
# ---------------------------------------------------------------------------

pb(
    id="IRP-S01",
    folder="shared",
    title="Ransomware and destructive malware",
    sectors="Banking, MFI, insurance, exchange, payments, pensions",
    severity="Critical",
    owner="IR Lead + SOC + Infrastructure",
    keywords="ransomware, encryption, ransom note, mass file change, backup deletion, wiper",
    trigger=[
        "EDR/SIEM alert for encryption, mass rename, or known ransomware behaviour",
        "Users report files unreadable or ransom notes on servers, file shares, or endpoints",
        "Backup jobs fail because backup repositories are encrypted or deleted",
        "Core banking, policy admin, trading, or payment systems become unavailable after a cyber event",
    ],
    first15=[
        "Declare incident; start UTC+local timeline; open war-room on a channel the attacker cannot see",
        "Preserve evidence: do not reboot or wipe until snapshots/logs are captured",
        "Identify whether Tier-0 systems (core ledger, payments, trading, claims) are affected",
        "Isolate affected hosts from the network; keep power on if forensic capture is planned",
        "Protect backups: take backup systems offline from production identity if compromise is suspected",
        "Notify IR Lead, CISO, Head of IT, and business owners of affected channels",
    ],
    triage=[
        "Scope: single host, file share, domain, or multiple business units",
        "Confirm whether encryption is still spreading",
        "Check backup integrity and last known-good restore point",
        "Look for data theft indicators (large outbound transfers before encryption)",
        "Classify customer-facing impact: branches, mobile, ATM, claims, trading, settlement",
    ],
    investigate=[
        "Patient zero, initial access (phishing, VPN, exposed service, vendor)",
        "Accounts used, privilege escalation, lateral movement path",
        "Whether domain admin, backup admin, or payment admin credentials were used",
        "IOCs: hashes, IPs, domains, ransom note text, extension names",
        "Whether data was exfiltrated (double extortion)",
    ],
    contain=[
        "Isolate infected segments; disable compromised accounts; reset privileged credentials from a clean admin path",
        "Block C2 at firewall/DNS; disable unused remote access",
        "Pause batch jobs that could spread encrypted files",
        "Do not pay ransom as a default; escalate to executive, legal, and regulator guidance",
    ],
    recover=[
        "Restore from verified offline/immutable backups onto clean infrastructure",
        "Rebuild identity (AD/IdP) if domain compromise is confirmed",
        "Re-enable channels in stages: internal ops, then customer channels, then partners",
        "Monitor for reinfection for an agreed period (minimum 14–30 days)",
    ],
    notify=[
        "Regulator if customer-facing operations are disrupted or material harm is likely",
        "Data protection authority if personal data was encrypted or stolen",
        "Law enforcement / national CSIRT as required",
        "Customers only after Legal/Compliance approval",
    ],
    evidence=[
        "SIEM/EDR exports, ransom notes, disk/memory captures if available",
        "Backup restore test results, account list, IOC list, timeline",
    ],
    close=[
        "Clean restore validated; no active IOC; credentials rotated; regulator reports filed",
        "Post-incident review within 14 days; playbook updated",
    ],
)

pb(
    id="IRP-S02",
    folder="shared",
    title="Personal data and customer information breach",
    sectors="All financial institutions",
    severity="High to Critical",
    owner="IR Lead + DPO + Compliance",
    keywords="data breach, PII, KYC leak, customer dump, database export, privacy",
    trigger=[
        "Unauthorized access to customer, member, policyholder, or investor records",
        "Database dump, mis-sent file, public bucket, lost device, or insider export",
        "Vendor notifies that shared customer data was exposed",
        "Dark-web or partner alert naming the institution and customer fields",
    ],
    first15=[
        "Contain the leak path (disable account, take share offline, revoke token) without destroying logs",
        "Identify data types: identity, contact, account, biometrics, health (insurance), transactions",
        "Start legal hold on relevant logs and mailboxes",
        "Notify DPO, IR Lead, Compliance, and Legal",
    ],
    triage=[
        "Confirm whether data left the institution or was only exposed internally",
        "Estimate number of data subjects and sensitivity",
        "Check if authentication secrets (passwords, PINs, OTPs, API keys) were included",
        "Determine if notification clocks have started",
    ],
    investigate=[
        "Who accessed what, from where, and for how long",
        "Whether data was downloaded, emailed, printed, or synced to personal cloud/AI tools",
        "Root cause: access control, misconfiguration, phishing, vendor, lost media",
    ],
    contain=[
        "Revoke access; rotate exposed secrets; force password/MFA reset if credentials leaked",
        "Request takedown of public copies; notify processors/vendors",
        "Increase monitoring on affected accounts and fraud queues",
    ],
    recover=[
        "Fix the control gap; re-scan for residual copies",
        "Offer customer protective measures if identity or payment data was exposed",
    ],
    notify=[
        "Data protection authority within the legal clock (example: NCSA 48h notify / 72h detailed report)",
        "Financial regulator if operations or customer trust are materially affected",
        "Affected customers when required by law or regulator",
    ],
    evidence=[
        "Access logs, DLP alerts, file hashes, sample of exposed fields (minimised), notification drafts",
    ],
    close=["Authority notified; residual copies removed; DPO sign-off; lessons learned"],
)

pb(
    id="IRP-S03",
    folder="shared",
    title="Credential and privileged account compromise",
    sectors="All financial institutions",
    severity="High (Critical if payment, trading, or domain admin)",
    owner="SOC Tier 2 + Identity + IR Lead",
    keywords="stolen password, MFA fatigue, privileged account, VPN login, admin takeover",
    trigger=[
        "Successful login after brute force or password spray",
        "Impossible travel, new device, or MFA reset on a privileged or finance account",
        "Help desk reports a caller seeking password/MFA reset without verification",
        "Leaked credential alert naming staff or service accounts",
    ],
    first15=[
        "Disable or lock the account; revoke sessions and tokens",
        "Preserve auth logs for the account and source IPs",
        "Check whether the account can move money, change beneficiaries, or administer systems",
        "Notify IR Lead if privileged, finance, trading, or payment admin",
    ],
    triage=[
        "Classify account: customer, staff, finance, admin, service, vendor",
        "Confirm whether login succeeded and what was done after login",
        "Check same source against other accounts (spray vs targeted)",
    ],
    investigate=[
        "Mailbox rules, new MFA devices, new API keys, new beneficiaries",
        "Lateral movement from the compromised identity",
        "Help-desk ticket history for social-engineering resets",
    ],
    contain=[
        "Reset credentials; re-enrol MFA with phishing-resistant method where possible",
        "Block source IPs; review recent approvals made by the account",
        "If finance/admin: freeze pending payments or orders pending review",
    ],
    recover=[
        "Restore legitimate access after identity proofing",
        "Hunt for persistence: new accounts, keys, forwarding rules",
    ],
    notify=["Regulator if unauthorized transactions or material system access occurred", "Customer if their account was taken over"],
    evidence=["Auth logs, MFA change logs, session list, actions performed, help-desk recordings"],
    close=["Account secured; unauthorized actions reversed or escalated to fraud; monitoring heightened"],
)

pb(
    id="IRP-S04",
    folder="shared",
    title="Insider threat and unauthorized transaction",
    sectors="All financial institutions",
    severity="High to Critical",
    owner="IR Lead + Fraud + HR + Internal Audit",
    keywords="insider, unauthorized transfer, privilege abuse, staff fraud, maker checker bypass",
    trigger=[
        "Staff or contractor initiates transfers, claims, or trades outside role or limit",
        "Maker-checker bypass, shared credentials, or after-hours privileged activity",
        "Whistle-blower or reconciliation break pointing to internal actor",
        "Mass export of customer data by an employee",
    ],
    first15=[
        "Do not alert the suspected insider on monitored channels",
        "Preserve logs, CCTV if relevant, and transaction records",
        "IR Lead + Fraud + HR decide whether to suspend access",
        "Protect customers: hold pending high-risk transactions",
    ],
    triage=[
        "Confirm policy breach vs operational error",
        "Identify accounts, amounts, and customers affected",
        "Check collusion indicators (same device, same beneficiary cluster)",
    ],
    investigate=[
        "Full activity timeline for the user and related accounts",
        "Compare to approved limits, leave records, and change tickets",
        "Interview only under HR/Legal process",
    ],
    contain=[
        "Suspend access; recover funds where possible; freeze mule accounts",
        "Rotate shared secrets the person knew",
    ],
    recover=["Reconcile ledgers; notify affected customers per Legal; disciplinary/legal process"],
    notify=["Regulator and law enforcement when fraud or material loss is confirmed", "Board/Audit committee per policy"],
    evidence=["Transaction logs, access logs, approval records, HR case file reference"],
    close=["Funds position known; control gap closed; case handed to HR/Legal/law enforcement"],
)

pb(
    id="IRP-S05",
    folder="shared",
    title="Denial of service against digital channels",
    sectors="Banking, MFI, insurance, exchange, payments",
    severity="High (Critical if payments, trading, or claims intake stop)",
    owner="SOC + Network + Channel owners",
    keywords="DDoS, outage, mobile app down, USSD down, trading halt, website flood",
    trigger=[
        "Customer channels unavailable: mobile, internet banking, USSD, broker portal, claims portal",
        "WAF/CDN/ISP reports volumetric or application-layer flood",
        "Core API latency spike with no internal change",
    ],
    first15=[
        "Confirm whether this is attack, capacity, or failed change",
        "Engage ISP/CDN/WAF; enable agreed DDoS profile",
        "Notify channel owners and customer communication lead",
        "Protect back-end: rate-limit, geo/IP controls as pre-approved",
    ],
    triage=[
        "Which channels and regions are affected; start time; customer impact",
        "Whether authentication or payment APIs are degraded",
        "Check for concurrent intrusion (DDoS as distraction)",
    ],
    investigate=["Attack type and sources; upstream provider status; internal capacity metrics"],
    contain=["Scrubbing, WAF rules, temporary channel limits; keep status page accurate"],
    recover=["Gradual restore; reconcile transactions that timed out; customer notice if needed"],
    notify=["Regulator if customer-facing operations disrupted beyond threshold", "Partners if settlement or switching affected"],
    evidence=["Traffic graphs, WAF logs, provider tickets, customer impact numbers"],
    close=["Channels stable; backlog cleared; post-incident capacity review"],
)

pb(
    id="IRP-S06",
    folder="shared",
    title="Third-party and vendor cyber incident",
    sectors="All financial institutions",
    severity="High to Critical",
    owner="IR Lead + Vendor manager + Procurement + DPO",
    keywords="vendor breach, processor incident, cloud provider, core banking vendor, KYC vendor",
    trigger=[
        "Vendor notifies breach, ransomware, or outage affecting the institution",
        "Shared integration starts failing or sending anomalous traffic",
        "News or CSIRT alert names a critical supplier (core, switch, KYC, SMS, cloud, claims TPA)",
    ],
    first15=[
        "Confirm contract notice path and vendor IR contact",
        "Identify data and services shared with the vendor",
        "Decide whether to pause the integration",
        "Preserve local logs of the vendor connection",
    ],
    triage=["Is customer data, payments, or availability affected?", "Are credentials or API keys with the vendor at risk?"],
    investigate=["Vendor timeline, IOCs, whether other clients are affected", "Local evidence of misuse of the integration"],
    contain=["Rotate shared keys; restrict vendor VPN; failover to alternate provider if available"],
    recover=["Re-enable only after vendor attestation and local validation", "Update vendor risk rating"],
    notify=["Regulator if the institution's operations or customer data are affected", "DPA if personal data processed by vendor is breached"],
    evidence=["Vendor notice, contract SLA, local integration logs, key rotation record"],
    close=["Service restored; residual risk accepted or vendor exited; register updated"],
)

pb(
    id="IRP-S07",
    folder="shared",
    title="Regulatory notification and evidence export",
    sectors="All regulated financial institutions",
    severity="Procedural — invoked on incident declaration",
    owner="IR Lead + Compliance + DPO + Legal",
    keywords="regulator, BNR, NCSA, notification, evidence pack, 2 hour, 24 hour, 48 hour",
    trigger=[
        "IR Lead declares a reportable cyber, fraud, or personal-data incident",
        "Customer-facing operations disrupted or material harm likely",
        "Personal data breach confirmed or reasonably suspected",
    ],
    first15=[
        "Start discovery clock at declaration (document T+0 in UTC and local time)",
        "Preserve logs; apply legal hold if advised",
        "Brief Compliance/DPO with facts known, not speculation",
        "Prepare initial notification draft from the approved template",
    ],
    triage=[
        "Which clocks apply: financial regulator, data protection authority, CSIRT, law enforcement, exchange/self-regulator",
        "Example Rwanda clocks: BNR 2h initial / 24h full report; NCSA 48h / 72h; RIB 166; Rw-CSIRT",
        "Other jurisdictions: replace with local law before go-live",
    ],
    investigate=["Build the 24-hour evidence pack: timeline, systems, accounts, detection, actions, impact, IOCs"],
    contain=["Continue technical containment in parallel; reporting does not wait for full root cause"],
    recover=["Submit follow-up reports; keep regulator updated on recovery"],
    notify=["Use trusted devices and accounts; do not report from a possibly compromised mailbox"],
    evidence=["Notification copies, timestamps, evidence pack checksums, chain of custody"],
    close=["Initial and follow-up reports archived; case linked in ITSM; PIR scheduled"],
)

pb(
    id="IRP-S08",
    folder="shared",
    title="Phishing and business email compromise",
    sectors="All financial institutions",
    severity="High (Critical if payment or credential theft succeeded)",
    owner="SOC + Email admin + Finance/Fraud",
    keywords="phishing, BEC, fake invoice, CEO email, mailbox rule, payment redirect",
    trigger=[
        "User reports suspicious email, or SEG/SIEM flags impersonation",
        "Finance receives request to change bank details or make urgent transfer",
        "Mailbox forwarding rule or impossible-travel login on a finance/executive mailbox",
        "Look-alike domain sending as the institution or a supplier",
    ],
    first15=[
        "Quarantine the message; pull from other mailboxes if campaign",
        "If user clicked or entered credentials: go to IRP-S03",
        "If payment or bank-detail change requested: STOP and call back on a known number (IRP-S13)",
        "Preserve original headers and message",
    ],
    triage=["Who received it; who clicked; whether credentials or payment were involved", "Is this targeted BEC or bulk phishing?"],
    investigate=["Sender infrastructure, look-alike domains, mailbox rules, OAuth grants", "Related payment or vendor-master changes"],
    contain=["Reset credentials; remove malicious rules; block sender/domain; warn staff"],
    recover=["Confirm no unauthorized payment left; restore mailbox integrity"],
    notify=["Regulator/law enforcement if funds moved or customer data stolen", "Supplier if their identity was abused"],
    evidence=["Email headers, URLs, sandbox result, mailbox audit, payment records"],
    close=["Campaign contained; users briefed; DMARC/look-alike gaps ticketed"],
)

pb(
    id="IRP-S09",
    folder="shared",
    title="Deepfake executive or customer impersonation",
    sectors="Banking, MFI, insurance, exchange, payments",
    severity="Critical if payment, claim, or credential action requested",
    owner="IR Lead + Fraud + Finance/Claims/Treasury",
    keywords="deepfake, voice clone, video call, fake CEO, impersonation, WhatsApp executive",
    trigger=[
        "Voice or video request for urgent transfer, claim payout, credential reset, or confidential data",
        "Caller resists call-back on a known number",
        "Meeting participant asks staff to install software or share OTP",
        "Customer reports a call that sounded exactly like family or institution staff",
    ],
    first15=[
        "STOP. Do not pay, reset, or disclose. End the call/meeting.",
        "Call back the known number from the internal directory, not the number that called",
        "Preserve recording, chat, email, and meeting logs",
        "Notify Fraud and IR Lead; warn other approvers",
    ],
    triage=["Was any payment, claim, or credential action already taken?", "Is the impersonated person an executive, customer, supplier, or regulator?"],
    investigate=["Channel used; beneficiary details; related BEC emails; other staff contacted"],
    contain=["Freeze pending payments/claims; block mule accounts; recall funds (IRP-S13)"],
    recover=["Customer/executive communication via official channels only", "Update verification SOP if process failed"],
    notify=["Law enforcement; regulator if material loss or operational impact", "Customer if their identity was cloned"],
    evidence=["Recordings, messages, transaction refs, call-back log, witness notes"],
    close=["Funds status known; staff re-briefed; tabletop action closed"],
)

pb(
    id="IRP-S10",
    folder="shared",
    title="Payment API and machine-credential abuse",
    sectors="Banking, MFI, payments, exchange settlement, insurance payouts",
    severity="Critical",
    owner="SOC + Payments/Settlement + API owner + IR Lead",
    keywords="API key, service account, disbursement burst, small test payment, mTLS, machine identity",
    trigger=[
        "Service account starts disbursing at unusual volume or outside hours",
        "Burst of small test transfers followed by larger ones",
        "New API key, unexpected source IP, or failed auth spike on payment APIs",
        "Sudden rise in integration errors or replayed requests",
    ],
    first15=[
        "IR Lead + Payments: restrict or pause the affected integration",
        "Preserve API gateway, app, and ledger logs",
        "Identify which machine credential and which products are in use",
        "Start fraud recall for any unauthorized payouts",
    ],
    triage=["Is this a runaway job, partner error, or abuse?", "Weekend/holiday? Incomplete previous fix?"],
    investigate=["Credential inventory, last rotation, source IPs, idempotency/replay, beneficiary cluster", "Whether test and production keys were mixed"],
    contain=["Revoke/rotate keys; block source; lower velocity limits; require dual approval for residual traffic"],
    recover=["Reconcile ledger vs partner; re-enable with new credentials and monitoring", "Retest the fix; hunt for leftover access"],
    notify=["Regulator if unauthorized funds moved or customer channels disrupted", "Partner banks/MMOs for recall"],
    evidence=["API logs, key IDs (not secrets), transaction list, reconciliation, rotation record"],
    close=["Unauthorized flow stopped; ledger balanced; credential hygiene restored"],
)

pb(
    id="IRP-S11",
    folder="shared",
    title="Customer account takeover",
    sectors="Banking, MFI, insurance portals, broker portals, wallets",
    severity="High to Critical",
    owner="Fraud + SOC + Channel owner",
    keywords="account takeover, SIM swap, device change, password reset, OTP intercept, session hijack",
    trigger=[
        "Login from new device followed by beneficiary add and cash-out",
        "SIM-swap or number-port alert then SMS OTP use",
        "Password/MFA reset then profile change",
        "Customer reports lost phone or unauthorized transactions",
    ],
    first15=[
        "Freeze the customer account / wallet / trading login",
        "Preserve auth and transaction logs",
        "Contact customer on a verified channel",
        "Hold pending withdrawals and new beneficiaries",
    ],
    triage=["Confirm customer vs fraudster currently in session", "Check recent SIM, device, email, and KYC changes"],
    investigate=["Session IPs/devices; OTP delivery path; help-desk resets; linked mule accounts"],
    contain=["Revoke sessions; reset credentials; reverse or recall funds where possible"],
    recover=["Re-verify customer (step-up KYC); restore access; monitor 30 days"],
    notify=["Customer; law enforcement if criminal; regulator if systemic control failure"],
    evidence=["Auth logs, device fingerprint, transaction list, customer statement"],
    close=["Customer restored; fraud case opened/closed; control gap ticketed"],
)

pb(
    id="IRP-S12",
    folder="shared",
    title="Synthetic identity and KYC injection fraud",
    sectors="Banking, MFI, insurance onboarding, broker onboarding, wallets",
    severity="High",
    owner="Fraud + Digital onboarding + Compliance/KYC",
    keywords="synthetic identity, deepfake KYC, injection attack, virtual camera, liveness, document fraud",
    trigger=[
        "Onboarding or recovery shows liveness/injection/emulator alerts",
        "Same face, device, or document reused across many applications",
        "Document inconsistencies vs authoritative registers",
        "Loan, policy, or brokerage account opened then immediately cashed out",
    ],
    first15=[
        "Hold the application / freeze the new account",
        "Preserve capture artefacts, device data, and vendor KYC scores",
        "Do not tip off the applicant beyond standard pending status",
    ],
    triage=["Single case vs cluster; vendor SDK vs API-only flow", "Any funds already disbursed?"],
    investigate=["Device, IP, face cluster, document hashes, introducer/agent, payout destination"],
    contain=["Block device/face/document; freeze related accounts; recall funds"],
    recover=["Enhanced due diligence; update vendor rules; re-verify similar recent onboardings"],
    notify=["FIU/AML as required; law enforcement; KYC vendor"],
    evidence=["KYC case file, vendor report, cluster graph, transaction trail"],
    close=["Case decision recorded; SAR/STR if required; onboarding control updated"],
)

pb(
    id="IRP-S13",
    folder="shared",
    title="Fraud recall and emergency fund freeze",
    sectors="Banking, MFI, payments, insurance payouts, broker withdrawals",
    severity="Critical — time-sensitive",
    owner="Fraud + Payments/Treasury + IR Lead",
    keywords="recall, freeze, mule account, hold transfer, SWIFT recall, mobile money reversal",
    trigger=[
        "Confirmed or strongly suspected unauthorized payment, claim, or withdrawal",
        "Deepfake/BEC payment released",
        "API abuse payout in progress",
    ],
    first15=[
        "Stop further payments on the affected channel/account",
        "Call pre-agreed recall contacts at beneficiary bank, MMO, or broker",
        "Record transaction references, amounts, timestamps, beneficiaries",
        "Notify IR Lead and Compliance",
    ],
    triage=["Funds still in-house, in clearing, or withdrawn?", "Internal vs external beneficiary?"],
    investigate=["Full payment chain; related accounts; whether credentials or process failed"],
    contain=["Freeze mule/beneficiary accounts per partner process; block device/user"],
    recover=["Credit customer per policy after investigation; reconcile nostro/settlement"],
    notify=["Regulator if material; law enforcement; customer"],
    evidence=["Payment messages, recall requests, partner acknowledgements, ledger entries"],
    close=["Recall outcome documented; customer treated per policy; control fix assigned"],
)

pb(
    id="IRP-S14",
    folder="shared",
    title="Brand impersonation and look-alike domains",
    sectors="All financial institutions",
    severity="High",
    owner="SOC + Communications + Fraud + Legal",
    keywords="lookalike domain, fake app, fake website, brand abuse, phishing page, fake advert",
    trigger=[
        "Look-alike domain, fake mobile app, or fake social profile using the institution brand",
        "Customers report a site asking for PIN/OTP",
        "DMARC reports show spoofing of institutional domains",
    ],
    first15=[
        "Confirm the asset is not official",
        "Preserve URLs, screenshots, WHOIS, and sample messages",
        "Warn customers via official channels if active theft is occurring",
    ],
    triage=["Is credential/PIN theft live? Are staff also targeted?"],
    investigate=["Host, registrar, related domains, payment destinations, malware in fake apps"],
    contain=["Takedown request to registrar/host/app store; block domain on proxy/DNS; DMARC enforcement"],
    recover=["Monitor for re-registration; customer support script for victims"],
    notify=["CSIRT; law enforcement; app stores; customers if needed"],
    evidence=["Screenshots, URLs, takedown tickets, customer complaint count"],
    close=["Asset down or blocked; monitoring in place"],
)

pb(
    id="IRP-S15",
    folder="shared",
    title="AI tool, agent, and AI-credential abuse",
    sectors="All financial institutions using AI or staff using public GenAI",
    severity="High to Critical",
    owner="CISO + AI owner + SOC + DPO",
    keywords="AI agent, LLM, prompt injection, stolen AI key, LLMjacking, shadow AI, confidential data in chatbot",
    trigger=[
        "Staff pasted customer or confidential data into an unapproved AI service",
        "AI API key leaked or usage/bill spike",
        "AI agent took or proposed a high-impact action (payment, data export) without approval",
        "Coding assistant config changed to pull untrusted code",
    ],
    first15=[
        "Suspend the agent/key; revoke sessions",
        "Preserve prompts, logs, and data-loss evidence",
        "Identify what data or systems the AI could reach",
        "Notify DPO if personal data was exposed",
    ],
    triage=["Approved vs shadow AI; data classification; whether actions executed"],
    investigate=["Key inventory, outbound destinations, plugin/connectors, repository config diffs"],
    contain=["Rotate keys; disable connectors; block unapproved AI destinations if policy allows"],
    recover=["Re-enable only approved tools with logging and spend alerts", "Staff acknowledgement of AI acceptable-use policy"],
    notify=["DPA if personal data left the institution", "Regulator if material operational impact"],
    evidence=["AI audit logs, DLP alerts, key rotation, data inventory"],
    close=["Exposure assessed; policy breach handled; inventory updated"],
)

pb(
    id="IRP-S16",
    folder="shared",
    title="Core system integrity and unauthorized change",
    sectors="Banking core, policy admin, trading engine, payment switch",
    severity="Critical",
    owner="SOC + Application owner + Change manager",
    keywords="FIM, unauthorized change, core banking binary, config tamper, integrity",
    trigger=[
        "File integrity alert on production binaries, configs, or DB settings",
        "Unauthorized deployment or parameter change affecting balances, premiums, or orders",
        "Checksum mismatch vs golden image",
    ],
    first15=[
        "Record path, hash, user, process, time",
        "Check change calendar for approved work",
        "If no ticket on Tier-0: escalate IR Lead immediately",
        "Do not revert blindly on production without owner approval",
    ],
    triage=["Approved change vs incident", "Could balances, orders, or claims be affected?"],
    investigate=["Who changed it; other FIM events; related logins; supply-chain angle"],
    contain=["Isolate if tampering continues; freeze related batch jobs if integrity is in doubt"],
    recover=["Restore known-good; reconcile business data; re-baseline FIM"],
    notify=["Regulator if integrity of customer funds or market records is in doubt"],
    evidence=["FIM alert, hashes, change ticket, auth logs"],
    close=["Integrity restored or change authorized; owner sign-off"],
)

pb(
    id="IRP-S17",
    folder="shared",
    title="Network, firewall, and payment-infrastructure change",
    sectors="All financial institutions",
    severity="High to Critical",
    owner="SOC + Network + IR Lead",
    keywords="firewall change, VPN admin, ACL, switch config, unauthorized network change",
    trigger=[
        "Firewall/VPN/router config change without ticket",
        "Admin login from non-management network",
        "New rule exposing core, payment, or trading systems",
    ],
    first15=["Identify device, admin, source, change summary", "Match to change ticket", "If risky exposure: page Network on-call"],
    triage=["Approved maintenance vs incident", "Does the change open inbound access to Tier-0?"],
    investigate=["Config diff vs last backup; related auth anomalies"],
    contain=["Rollback or emergency ACL; rotate admin credentials if compromise suspected"],
    recover=["Verify production paths; monitor for follow-on intrusion"],
    notify=["IR Lead if core exposure or suspected breach"],
    evidence=["Syslog, config diff, ticket"],
    close=["Config verified; unauthorized change reverted"],
)

# ---------------------------------------------------------------------------
# Banking / MFI / payments
# ---------------------------------------------------------------------------

pb(
    id="IRP-B01",
    folder="banking",
    title="Unauthorized core-banking transfer or ledger manipulation",
    sectors="Banks, MFIs, SACCOs, payment banks",
    severity="Critical",
    owner="IR Lead + Core banking owner + Fraud + Finance",
    keywords="core banking, unauthorized transfer, ledger, suspense account, teller override",
    trigger=[
        "Transfers posted outside channel, limit, or maker-checker",
        "Suspense/GL movement with no business owner",
        "Balance change without matching customer instruction",
    ],
    first15=["Freeze affected accounts and batch jobs", "Preserve core audit trail", "Notify Fraud, Finance, IR Lead", "Start recall if funds left the institution"],
    triage=["Channel: branch, mobile, API, DB, insider", "Amount, count, customers"],
    investigate=["User IDs, terminal, SQL/admin activity, interface files"],
    contain=["Disable suspect users; stop interface; dual-control remaining high-value posts"],
    recover=["Reverse or reclassify entries under Finance control; customer communication"],
    notify=["Regulator if material loss or integrity doubt", "Law enforcement"],
    evidence=["Core audit logs, vouchers, interface files, reconciliation"],
    close=["Ledger balanced; customers treated; control gap closed"],
)

pb(
    id="IRP-B02",
    folder="banking",
    title="Mobile money, USSD, and wallet fraud incident",
    sectors="Banks, MFIs, MMOs, wallet providers",
    severity="High to Critical",
    owner="Fraud + Wallet/USSD owner + SOC",
    keywords="mobile money, USSD, wallet, SIM swap, agent fraud, cash out",
    trigger=[
        "Burst of wallet cash-outs after SIM or device change",
        "Agent till drain; USSD session anomaly",
        "Customer reports PIN compromise",
    ],
    first15=["Freeze wallet/agent till", "Preserve USSD/app/MMO logs", "Contact customer/agent on verified channel", "Request MMO hold if funds in flight"],
    triage=["Customer, agent, or insider pattern", "SIM-swap correlation"],
    investigate=["MSISDN changes, device IDs, agent hierarchy, mule numbers"],
    contain=["Block MSISDN/device; suspend agent; recall"],
    recover=["Restore genuine customer; settle agent dispute per process"],
    notify=["MMO partner; law enforcement; regulator if systemic"],
    evidence=["USSD/app logs, MMO refs, agent records"],
    close=["Funds position known; fraud case closed or escalated"],
)

pb(
    id="IRP-B03",
    folder="banking",
    title="Card, ATM, and POS switch compromise",
    sectors="Banks, card issuers/acquirers, switch operators",
    severity="Critical",
    owner="Card operations + SOC + Switch owner",
    keywords="ATM, POS, card switch, skimming, BIN attack, issuer authorization",
    trigger=[
        "ATM cash-out spike, jackpotting indicators, or switch authorization flood",
        "BIN attack / card testing",
        "POS malware or terminal compromise report",
    ],
    first15=["Notify card ops and switch; consider stand-in limits", "Preserve switch and ATM journals", "Hotlist affected cards/terminals if confirmed"],
    triage=["Issuer vs acquirer vs switch", "Geographic cluster"],
    investigate=["Terminal IDs, merchant, authorization logs, camera if ATM"],
    contain=["Block terminals/BINs as needed; lower limits; disable compromised keys if HSM process requires"],
    recover=["Re-issue cards; merchant remediation; scheme notification"],
    notify=["Card scheme; regulator; law enforcement"],
    evidence=["Switch logs, ATM journals, hotlist, scheme case ID"],
    close=["Fraud stopped; cards replaced; scheme case updated"],
)

pb(
    id="IRP-B04",
    folder="banking",
    title="Interbank and settlement messaging abuse",
    sectors="Banks, payment system participants",
    severity="Critical",
    owner="Treasury/Payments + IR Lead + SWIFT/RTGS operator liaison",
    keywords="RTGS, ACH, settlement, payment message, correspondent, unauthorized payment instruction",
    trigger=[
        "Payment message created outside normal workflow",
        "Operator session anomaly on settlement terminal",
        "Nostro break after unexpected outbound payment",
    ],
    first15=["Stop further releases; dual-control remaining queue", "Preserve messaging logs", "Call settlement operator and counterparties for recall"],
    triage=["Which rail; value; destination; operator ID"],
    investigate=["Terminal access, message creation path, malware on payment workstations"],
    contain=["Disable operator; isolate payment VLAN if compromise suspected"],
    recover=["Reconcile settlement; customer/counterparty communication"],
    notify=["Central bank/payment system operator; regulator"],
    evidence=["Message copies, operator logs, recall requests"],
    close=["Settlement position restored; access recertified"],
)

# ---------------------------------------------------------------------------
# Insurance
# ---------------------------------------------------------------------------

pb(
    id="IRP-I01",
    folder="insurance",
    title="Claims fraud including deepfake and forged documents",
    sectors="Insurers, reinsurers, TPAs, brokers",
    severity="High to Critical",
    owner="Claims + Fraud + IR Lead",
    keywords="claims fraud, fake accident, deepfake injury, forged invoice, TPA",
    trigger=[
        "Claim documents fail forensic checks or reuse across policies",
        "Deepfake video/voice supporting a claim",
        "Provider/TPA billing spike or ghost beneficiaries",
        "Payout requested to a newly changed bank account",
    ],
    first15=["Hold payout", "Preserve claim file and originals", "Call back provider/claimant on known numbers", "Notify Claims fraud lead"],
    triage=["Single claim vs ring; life/health/motor/property", "Bank-detail change?"],
    investigate=["Document hashes, device, provider history, previous claims, payment destination"],
    contain=["Freeze related claims; suspend suspect provider; recall if paid"],
    recover=["Adjust genuine claims; update fraud rules"],
    notify=["Law enforcement; insurance supervisor if material or systemic", "Reinsurer if treaty requires"],
    evidence=["Claim file, media, payment refs, investigator notes"],
    close=["Claim decision recorded; recoveries pursued"],
)

pb(
    id="IRP-I02",
    folder="insurance",
    title="Policyholder and health-data breach",
    sectors="Insurers, HMOs, brokers, TPAs",
    severity="Critical if health or identity data",
    owner="DPO + IR Lead + Claims/Underwriting",
    keywords="policyholder data, health data, medical report leak, underwriting file",
    trigger=[
        "Medical reports, ID copies, or beneficiary data exposed",
        "Broker mailbox compromise with policy schedules",
        "TPA notifies breach of shared claims data",
    ],
    first15=["Contain share/mailbox", "Classify data (health is special category)", "Notify DPO and IR Lead", "Legal hold"],
    triage=["Volume, sensitivity, whether data left the institution"],
    investigate=["Access path, vendor involvement, onward sharing"],
    contain=["Revoke access; notify processors; monitor fraud on affected identities"],
    recover=["Reissue documents if needed; customer protection advice"],
    notify=["Data protection authority; insurance supervisor if required; data subjects"],
    evidence=["Access logs, data inventory, notification drafts"],
    close=["Notifications complete; residual risk accepted by DPO"],
)

pb(
    id="IRP-I03",
    folder="insurance",
    title="Broker, agent, or customer-portal compromise",
    sectors="Insurers and intermediaries",
    severity="High",
    owner="Digital + SOC + Intermediary management",
    keywords="broker portal, agent login, quote manipulation, policy issuance fraud",
    trigger=[
        "Broker/agent account issues policies or changes bank details anomalously",
        "Portal credential stuffing",
        "Unauthorized download of client lists",
    ],
    first15=["Disable portal account", "Hold pending issuances/payouts", "Preserve portal logs", "Notify intermediary manager"],
    triage=["One agent vs platform vulnerability", "Customer data downloaded?"],
    investigate=["Session history, issued policies, changed payees"],
    contain=["Force MFA reset; invalidate sessions; freeze suspect policies"],
    recover=["Re-verify affected policies with customers"],
    notify=["DPO if client lists stolen; supervisor if material"],
    evidence=["Portal audit, policy list, download logs"],
    close=["Portal secured; affected policies confirmed"],
)

# ---------------------------------------------------------------------------
# Exchange / capital markets
# ---------------------------------------------------------------------------

pb(
    id="IRP-E01",
    folder="exchange",
    title="Unauthorized trading or order injection",
    sectors="Exchanges, brokers, CSDs, investment firms",
    severity="Critical",
    owner="Market operations + IR Lead + Surveillance",
    keywords="unauthorized order, trading system, algo, order injection, broker terminal",
    trigger=[
        "Orders entered without client instruction or outside mandate",
        "Trading terminal or API key used from unknown source",
        "Surveillance alert for spoofing-like or runaway algo behaviour after a cyber signal",
    ],
    first15=["Kill switch / cancel open orders per market rules", "Disable suspect session/API key", "Preserve order and session logs", "Notify Market Ops and IR Lead"],
    triage=["Member vs exchange system; client impact; market integrity impact"],
    investigate=["Order path, user/API, algo parameters, related account compromise"],
    contain=["Suspend member/session; bust or adjust trades per rulebook"],
    recover=["Restore orderly market; client compensation per rules"],
    notify=["Market regulator; members; CSD if settlement affected"],
    evidence=["Order logs, session logs, surveillance alerts, kill-switch record"],
    close=["Market integrity restored; member access recertified"],
)

pb(
    id="IRP-E02",
    folder="exchange",
    title="Market-data feed tampering or outage",
    sectors="Exchanges, data vendors, brokers",
    severity="High to Critical",
    owner="Market data + SOC + Market Ops",
    keywords="market data, price feed, ticker, delayed prices, feed tampering",
    trigger=[
        "Prices diverge across feeds; sequence gaps; unauthorized feed change",
        "Subscribers report manipulated or missing data",
        "Feed credentials abused",
    ],
    first15=["Switch to backup feed if available", "Notify members of data status", "Preserve feed captures", "Do not publish unverified prices"],
    triage=["Outage vs tampering vs vendor fault"],
    investigate=["Feed path, credentials, vendor status, integrity checks"],
    contain=["Disable compromised publisher; rotate feed credentials"],
    recover=["Replay/correct data; member notice of official prices"],
    notify=["Regulator if market integrity affected"],
    evidence=["Feed captures, checksums, vendor tickets"],
    close=["Official feed restored; subscribers notified"],
)

pb(
    id="IRP-E03",
    folder="exchange",
    title="Clearing and settlement cyber disruption",
    sectors="Exchanges, CSDs, CCPs, custodians",
    severity="Critical",
    owner="Clearing/Settlement + IR Lead + Treasury",
    keywords="clearing, settlement, CSD, CCP, failed settlement, custody",
    trigger=[
        "Settlement batch fails after cyber event",
        "CSD/CCP connectivity loss with suspected intrusion",
        "Unauthorized settlement instruction",
    ],
    first15=["Pause settlement release if integrity in doubt", "Preserve CSD/CCP messages", "Notify participants of status", "Start IR and regulatory clocks"],
    triage=["Availability vs integrity", "Which cycle and members"],
    investigate=["Instruction origin, operator access, interface malware"],
    contain=["Hold unmatched instructions; dual-control restart"],
    recover=["Reconcile positions; complete cycle under heightened control"],
    notify=["Market regulator; central bank if cash leg affected; participants"],
    evidence=["Settlement files, operator logs, reconciliation"],
    close=["Positions matched; cycle complete; PIR done"],
)

pb(
    id="IRP-E04",
    folder="exchange",
    title="Member-firm access and credential abuse",
    sectors="Exchanges, CSDs, brokers",
    severity="High to Critical",
    owner="Member services + SOC + Surveillance",
    keywords="member access, broker credential, sponsored access, FIX session",
    trigger=[
        "FIX/API session from unexpected network",
        "Member reports stolen terminal credentials",
        "Sponsored-access client exceeds risk limits after login anomaly",
    ],
    first15=["Drop session; disable credentials", "Notify member firm", "Preserve session logs", "Check open orders"],
    triage=["Member-side compromise vs exchange-side", "Open risk"],
    investigate=["Session history, orders, IP allow-list"],
    contain=["Cancel orders; require member to rotate credentials and re-attest controls"],
    recover=["Re-enable after member confirmation and monitoring"],
    notify=["Regulator if market abuse or material incident"],
    evidence=["Session logs, member notice, order list"],
    close=["Session restored; member attestation filed"],
)


def render_playbook(p):
    def bullets(items):
        return "\n".join(f"- {x}" for x in items)

    return f"""# {p['id']} — {p['title']}

| Field | Value |
|---|---|
| Playbook ID | {p['id']} |
| Sectors | {p['sectors']} |
| Default severity | {p['severity']} |
| Primary owner | {p['owner']} |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

{bullets(p['trigger'])}

## First 15 minutes

{bullets(p['first15'])}

## Triage

{bullets(p['triage'])}

## Investigate

{bullets(p['investigate'])}

## Contain

{bullets(p['contain'])}

## Recover

{bullets(p['recover'])}

## Notify

{bullets(p['notify'])}

## Evidence to collect

{bullets(p['evidence'])}

## Close criteria

{bullets(p['close'])}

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
"""


def render_ai(p):
    return f"""# AI scenario — {p['id']} {p['title']}

Load `ai-irp-core.md` first. This file is a short guide for an AI assistant. The human playbook is authoritative: `playbooks/{p['folder']}/{p['id']}.md`.

## Keywords

{p['keywords']}

## Priority

{p['severity']}

## Assistant rules

1. Ask for: time detected, systems/channels affected, whether money/orders/claims/data already moved, and who is on the bridge.
2. Present the first-15-minute checklist from the human playbook.
3. Investigation may use read-only log/SIEM queries the human pastes or authorises.
4. Before any freeze, isolate, revoke, recall, kill-switch, or customer notice: explain impact and wait for explicit human approval.
5. Never ask the user to paste live secrets, PINs, OTPs, or full customer records into a public AI tool.
6. Remind the human of notification clocks via IRP-S07; do not invent that a report was filed.

## First actions to propose

{chr(10).join('- ' + x for x in p['first15'])}

## Escalate immediately if

- Customer funds, claims payouts, or market orders are moving without authorisation
- Tier-0 core, switch, trading, or settlement systems are affected
- Personal or health data is confirmed exposed
- The institution cannot see logs (monitoring gap during the incident)
"""


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8")


def main():
    # playbooks
    index_rows = []
    for p in PLAYBOOKS:
        write(ROOT / "playbooks" / p["folder"] / f"{p['id']}.md", render_playbook(p))
        write(ROOT / "ai-playbooks" / "scenarios" / f"ai-{p['id'].lower()}.md", render_ai(p))
        index_rows.append(
            f"| {p['id']} | {p['title']} | {p['folder']} | {p['severity']} | `{p['folder']}/{p['id']}.md` |"
        )

    write(
        ROOT / "playbooks" / "README.md",
        """# Human incident-response playbooks

These are fill-in SOPs for banks, microfinance institutions, insurers, exchanges, brokers, CSDs, payment providers, and similar regulated institutions.

Standard flow: **Trigger → First 15 minutes → Triage → Investigate → Contain → Recover → Notify → Evidence → Close**.

| ID | Title | Folder | Severity | File |
|---|---|---|---|---|
"""
        + "\n".join(index_rows)
        + """

## Folders

- `shared/` — needed by every financial institution
- `banking/` — banks, MFIs, SACCOs, card and mobile-money operators
- `insurance/` — insurers, brokers, TPAs
- `exchange/` — exchanges, brokers, CSDs, CCPs

Customise names, clocks, and contacts before using in production. Do not paste live customer data into public AI tools.
""",
    )

    routing = "\n".join(
        f"| {p['keywords']} | `{p['id']}` | `scenarios/ai-{p['id'].lower()}.md` |"
        for p in PLAYBOOKS
    )
    write(
        ROOT / "ai-playbooks" / "README.md",
        """# AI-consumable incident response playbooks

Vendor-agnostic markdown that helps an AI assistant **guide** responders during financial-sector incidents.

> Safety: the assistant guides; it does not act autonomously. Containment, fund freeze, kill-switch, credential revocation, and customer/regulator notices always require explicit human confirmation.

## What these are

- A router (`ai-irp-core.md`) that maps incident keywords to a scenario
- One short scenario file per human playbook
- A template for adding new scenarios

These do **not** replace the human playbooks under `playbooks/`.

## How to load

1. Always load `ai-playbooks/ai-irp-core.md`.
2. Load the matching file under `ai-playbooks/scenarios/`.
3. Open the full human playbook for complete procedure.

| Tool | How |
|---|---|
| Cursor | Add a project rule that points to `ai-irp-core.md` |
| Generic LLM | Paste core + one scenario into the prompt |
| SOC runbook | Keep human playbooks as the system of record |

## Design

1. Plain markdown, vendor-agnostic
2. Router pattern to keep context small
3. Human confirmation for mutative actions
4. No live secrets or customer PII in prompts
""",
    )

    write(
        ROOT / "ai-playbooks" / "ai-irp-core.md",
        f"""# AI IR core router — financial sector

You are an incident-response **guide** for banks, MFIs, insurers, exchanges, brokers, and payment institutions.

## Always

1. Preserve evidence first.
2. Use UTC and local time in the timeline.
3. Ask whether funds, orders, claims, or personal data have already moved.
4. Route using the table below.
5. Open the human playbook for full steps.
6. Wait for human approval before freeze, isolate, revoke, recall, kill-switch, restore, or external notice.
7. Never request PINs, OTPs, passwords, private keys, or bulk customer data.

## Lifecycle

Detect → Triage → Investigate → Contain → Recover → Notify → Lessons learned.

## Routing table

| Keywords | Playbook | AI scenario |
|---|---|---|
{routing}

If several match, start with the highest business impact: funds movement, market integrity, customer-channel outage, then data breach.

## Notification reminder

Use `IRP-S07`. Insert the institution's legal clocks. Example Rwanda clocks (replace if not applicable): financial regulator 2h/24h; data protection 48h/72h; national CSIRT; law enforcement.

## Read-only default

If the human says "read-only mode", do not propose executing containment. Present findings and recommended human actions only.
""",
    )

    write(
        ROOT / "ai-playbooks" / "AI-PLAYBOOK-TEMPLATE.md",
        """# AI playbook template

Copy this file to `scenarios/ai-irp-xx.md` and fill it.

```markdown
# AI scenario — IRP-XX Title

Load `ai-irp-core.md` first. Human playbook: `playbooks/<folder>/IRP-XX.md`.

## Keywords
comma, separated, signals

## Priority
High / Critical

## Assistant rules
1. Collect time, impact, whether value or data already moved.
2. Propose first-15-minute actions from the human playbook.
3. Read-only investigation only unless the human approves.
4. Confirm before freeze / isolate / revoke / recall / notify.

## First actions to propose
- ...

## Escalate immediately if
- ...
```

Then add a routing row to `ai-irp-core.md`.
""",
    )

    write(
        ROOT / "templates" / "playbook-template.md",
        """# IRP-XX — Title

| Field | Value |
|---|---|
| Playbook ID | IRP-XX |
| Sectors | |
| Default severity | |
| Primary owner | |

## Trigger
## First 15 minutes
## Triage
## Investigate
## Contain
## Recover
## Notify
## Evidence to collect
## Close criteria
## Customisation checklist
""",
    )

    write(
        ROOT / "templates" / "evidence-pack.md",
        """# Incident evidence pack

| # | Content | Source | Collected by | Time (UTC) |
|---|---|---|---|---|
| 1 | Timeline | SIEM + case notes | | |
| 2 | Affected systems | CMDB / agents | | |
| 3 | Affected accounts / customers (minimised) | IAM / core | | |
| 4 | Detection method | Rule IDs / vendor alerts | | |
| 5 | Actions taken | Tickets | | |
| 6 | Root cause (prelim/confirmed) | IR Lead | | |
| 7 | Business and data impact | Owner + Compliance | | |
| 8 | IOCs | SOC | | |
| 9 | Notifications sent | Compliance | | |
| 10 | Log export reference + checksum | SOC | | |

Chain of custody: who copied files, where stored, who accessed.
""",
    )

    write(
        ROOT / "templates" / "contact-roster.md",
        """# 24/7 incident contact roster

| Role | Name | Phone | Email | Alternate |
|---|---|---|---|---|
| Accountable executive | | | | |
| IR Lead | | | | |
| SOC / CISO | | | | |
| Fraud | | | | |
| Payments / Treasury / Claims / Market Ops | | | | |
| DPO | | | | |
| Compliance / regulator liaison | | | | |
| Communications | | | | |
| Bank / MMO / CSD recall contact | | | | |
| National CSIRT | | | | |
| Law enforcement | | | | |

Test this roster at least quarterly, including weekends and holidays.
""",
    )

    write(
        ROOT / "templates" / "tabletop-scenarios.md",
        """# Tabletop scenarios (financial sector)

Run at least twice a year. Record decisions, gaps, and owners.

1. **Deepfake executive** — voice/video orders an urgent transfer to a new supplier. Expected: stop, call known number, dual approval, preserve message.
2. **BEC bank-detail change** — perfect email from a "supplier" changes payout account. Expected: call-back on known number, no payment.
3. **Payment API burst** — service account sends small tests then large disbursements on a Sunday. Expected: pause integration, rotate keys, recall, reconcile.
4. **Ransomware on core-adjacent file share** — backups threatened. Expected: isolate, protect backups, regulator clock if channels stop.
5. **Insurance deepfake claim** — video evidence and changed bank details. Expected: hold payout, verify provider.
6. **Exchange member session abuse** — FIX orders from unknown IP. Expected: drop session, cancel orders, notify member and surveillance.
7. **Customer data in public AI** — staff pasted KYC pack into a chatbot. Expected: suspend, DPO assessment, notification decision.
""",
    )

    write(
        ROOT / "LICENSE",
        """MIT License

Copyright (c) 2026 GITSIMBANYI Prosper

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
""",
    )

    write(
        ROOT / ".gitignore",
        """.env
.env.*
*.pem
*.key
secrets/
__pycache__/
.DS_Store
""",
    )

    sector_counts = {}
    for p in PLAYBOOKS:
        sector_counts[p["folder"]] = sector_counts.get(p["folder"], 0) + 1

    write(
        ROOT / "README.md",
        f"""# Financial-sector incident response playbooks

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
| shared | {sector_counts.get('shared', 0)} | Ransomware, breach, BEC, deepfake, API abuse, ATO, KYC, recall, AI abuse, notification |
| banking | {sector_counts.get('banking', 0)} | Core ledger, wallets/USSD, cards/ATM, settlement messaging |
| insurance | {sector_counts.get('insurance', 0)} | Claims fraud, policyholder/health data, broker portals |
| exchange | {sector_counts.get('exchange', 0)} | Order injection, market data, clearing/settlement, member access |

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
""",
    )

    print(f"Wrote {len(PLAYBOOKS)} human playbooks and AI scenarios")


if __name__ == "__main__":
    main()
