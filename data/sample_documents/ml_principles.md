# Acme ML Principles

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
