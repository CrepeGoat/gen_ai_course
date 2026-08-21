"""
Create a small sample document corpus on disk so retrieval notebooks have
something realistic to chew on without internet access.
"""
from __future__ import annotations

from pathlib import Path


DOCS = {
    "company_handbook.md": """# Acme Corp Employee Handbook

## Vacation Policy
Full-time employees accrue 15 days of paid vacation per year, increasing
to 20 days after three years of service. Vacation requests must be submitted
at least two weeks in advance through the HR portal.

## Remote Work Policy
Employees may work remotely up to three days per week with manager approval.
Fully remote arrangements require approval from the department head and HR.

## Expense Reimbursement
Business expenses up to $500 may be approved by a direct manager. Expenses
above $500 require finance department approval. Submit receipts within 30
days through the expense portal.

## Code of Conduct
All employees are expected to treat colleagues with respect. Harassment,
discrimination, and retaliation are strictly prohibited and may result in
termination.
""",

    "product_faq.md": """# Acme Cloud Platform FAQ

## What regions are supported?
Acme Cloud runs in 14 regions worldwide. Primary regions include US-East,
US-West, EU-Central, EU-West, and Asia-Pacific Singapore.

## How is data encrypted?
All data is encrypted at rest with AES-256 and in transit with TLS 1.3.
Customers can also bring their own keys (BYOK) via the key management service.

## What is the SLA?
The platform offers a 99.95% uptime SLA for Standard tier and 99.99% for
Enterprise tier. Service credits apply automatically when SLAs are missed.

## How does billing work?
Billing is monthly, based on usage. Invoices are issued on the first business
day of each month. Payment is due within 30 days.
""",

    "engineering_runbook.md": """# Incident Response Runbook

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
""",

    "ml_principles.md": """# Acme ML Principles

## Reproducibility
Every production model must have a frozen training dataset, a pinned set of
dependencies, and a reproducible training script. Models cannot be deployed
without a tagged release.

## Evaluation
All models require offline evaluation before deployment. For generative
systems, this includes automated judges for relevance and faithfulness, and a
human review sample of at least 50 prompts.

## Monitoring
Deployed models must emit latency, throughput, error rate, and at least one
quality metric. Quality drift triggers an automatic alert to the owning team.

## Cost
Each model owner is responsible for tracking inference cost per request and
keeping it within the budget approved at the design review.
""",
}


def write_sample_documents(dest: str | Path = "data/sample_documents") -> Path:
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    for name, body in DOCS.items():
        path = dest / name
        if not path.exists():
            path.write_text(body, encoding="utf-8")
    return dest
