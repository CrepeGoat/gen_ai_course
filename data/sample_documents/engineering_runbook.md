# Incident Response Runbook

## Severity Levels
- Sev-1: Complete outage of a customer-facing service. Page on-call immediately.
- Sev-2: Major degradation affecting many customers. Acknowledge within 15 min.
- Sev-3: Minor issue affecting some customers. Respond within four hours.

## Steps During an Incident
1. Acknowledge the page and join the incident bridge.
2. Identify the impacted service from the monitoring dashboard.
3. Apply mitigations from the service playbook before debugging root cause.
4. Communicate status updates to customers every 30 minutes.
5. After resolution, write a postmortem within five business days.

## Postmortem Template
Each postmortem must cover: timeline, impact, root cause, what went well,
what went poorly, and action items with owners and due dates.
