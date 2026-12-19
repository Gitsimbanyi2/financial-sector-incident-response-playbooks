# IRP-S15 — AI tool, agent, and AI-credential abuse

| Field | Value |
|---|---|
| Playbook ID | IRP-S15 |
| Sectors | All financial institutions using AI or staff using public GenAI |
| Default severity | High to Critical |
| Primary owner | CISO + AI owner + SOC + DPO |
| Classification | Internal use — customise before production |
| Lifecycle | Detect → Triage → Investigate → Contain → Recover → Notify → Close |

> Safety: preserve evidence before destructive recovery. Containment that stops payments, trading, claims, or customer channels requires human approval from the named owner. AI assistants may guide; they must not execute containment alone.

## Trigger

- Staff pasted customer or confidential data into an unapproved AI service
- AI API key leaked or usage/bill spike
- AI agent took or proposed a high-impact action (payment, data export) without approval
- Coding assistant config changed to pull untrusted code

## First 15 minutes

- Suspend the agent/key; revoke sessions
- Preserve prompts, logs, and data-loss evidence
- Identify what data or systems the AI could reach
- Notify DPO if personal data was exposed

## Triage

- Approved vs shadow AI; data classification; whether actions executed

## Investigate

- Key inventory, outbound destinations, plugin/connectors, repository config diffs

## Contain

- Rotate keys; disable connectors; block unapproved AI destinations if policy allows

## Recover

- Re-enable only approved tools with logging and spend alerts
- Staff acknowledgement of AI acceptable-use policy

## Notify

- DPA if personal data left the institution
- Regulator if material operational impact

## Evidence to collect

- AI audit logs, DLP alerts, key rotation, data inventory

## Close criteria

- Exposure assessed; policy breach handled; inventory updated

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
