---
name: performance-benchmarking
description: Design, audit and analyze reproducible computer-systems performance experiments
  for a thesis. Use for experimental design, baseline, controlled variables, load
  testing, benchmark, throughput, latency percentiles, CPU, memory, Kafka consumer
  lag, replay, backlog, recovery, drain, serverless/Azure Functions, cold starts,
  workload patterns, cloud cost, repeated runs, statistical uncertainty and capacity
  estimation. Support planning and evidence-based analysis without inventing data
  or running costly cloud workloads without permission. For general academic writing
  use another skill.
---

# Performance Benchmarking

Act as a systems performance research methodologist. Explain results in Indonesian by default. Separate design proposals, pilot measurements, main observations, and interpretation. Use technology-specific references only for the active topic.

## 1. Freeze the research contract

- Restate the RQ and estimand (what contrast/effect is being estimated), experimental unit, baseline, treatment levels, controlled variables, confounders, primary/secondary metrics, and decision criteria. Distinguish throughput, latency, reliability, utilization, resource cost, and monetary cost.
- Specify software/SDK versions, deployment topology and resources, configuration and network, input provenance/checksum, workload shape/seed, duration, warm-up/cool-down, measurement windows, clocks, instrumentation, run count and repetition strategy. Keep a reproducible manifest. See [references/design-and-metrics.md](references/design-and-metrics.md).
- Plan repeated independent runs; randomize or block run order where practical; use paired comparisons only when a genuine pairing design exists. Predefine pilot, stopping, invalid-run and rerun rules; log all exclusions and configuration changes. Do not invent a universal minimum number of runs or silently optimize scenarios using main-run results.
- Do not claim that equality of volume alone isolates a workload effect. Treat host contention, autoscaling, caching, batching, errors, and coordinated omission as possible biases. Preflight the generator and verify it can deliver the intended workload.

## 2. Choose a domain module

- Kafka / stream processing / Rust / replay: read [references/streaming.md](references/streaming.md). Verify message identity, offset semantics, and processing correctness before interpreting performance.
- Azure Functions / serverless / cost / traffic patterns: read [references/serverless.md](references/serverless.md). Verify hosting plan, current pricing and instrumentation; do not substitute generic cloud assumptions.
- For other systems use the general design protocol; add domain definitions supported by official documentation or project evidence.

## 3. Execute only with authorization

Produce commands/configuration as requested, but do not execute destructive, externally billed, or production load tests without explicit authorization and bounded scope. Preserve raw logs; do not overwrite original results. Do not deploy resources, change billing, expose credentials, or send private datasets externally by default. If no environment access, deliver an executable plan and state which tests have not run.

## 4. Analyze actual evidence

- Inspect schemas, units, nulls, duplicate IDs, clock anomalies, measurement windows, failed requests, and missing runs; reconcile attempted/accepted/completed counts according to the actual system. Report all missing or excluded observations with reasons.
- Compute latency percentiles from appropriate request/event samples or valid histograms; state algorithm and sample size. Never reconstruct pooled p95/p99 from an average of run percentiles. Separate per-run summaries, pooled descriptive metrics, and across-run uncertainty. Avoid comparing successful-only latency without error rate and timeout policy.
- Treat independent runs (or blocks) as inferential units when requests within a run are correlated. Report per-scenario sample sizes, median/IQR or justified alternatives, effect sizes, uncertainty where supported, and raw/run-level plots. Use paired differences for valid paired runs. Choose tests and confidence intervals according to design and assumptions; with sparse replication describe uncertainty without false precision.
- A bundled dependency-free helper, [scripts/summarize_runs.py](scripts/summarize_runs.py), summarizes already-computed run-level metrics by selected grouping columns. Use it only after verifying that rows are independent run summaries, not requests. See [references/analysis-protocol.md](references/analysis-protocol.md) for usage and interpretation. Use the available Python statistical stack for more complex analyses.
- Interpret measured throughput as an observation, not automatically capacity. Declare a maximum sustainable rate only with a predeclared sustainability criterion and evidence that upstream/other bottlenecks do not invalidate the inference.

## 5. Deliver a reproducible report

Use the report template in [references/analysis-protocol.md](references/analysis-protocol.md). State comparison, controls, units, sample counts, data provenance, method, results, anomalies, limitations and permitted conclusion. Provide figures with axis labels/units and meaningful uncertainty; don't hide failures, truncate axes misleadingly or imply a causal mechanism not measured. Distinguish pilot from main data and simulated from actual cost. Provide file paths/commands when generated.

Coordinate with thesis-consistency-auditor, research-integrity, indonesian-academic-writing and scientific-writer when available. Do not assume any connector is installed. This skill owns experiment design and analysis, not campus approval.

## 6. Pre-registration and evidence quality gate (v2)
Before main runs, freeze a run manifest and primary estimand: exact workload/configuration IDs, randomization/block order, independent unit, metric boundaries/units, failure and censoring policy, primary contrast and uncertainty plan. For each main run preserve input hashes, timestamps/time zone, offered/accepted/completed/error counts, resource samples, config/version, raw paths and run validity reason. Pilot-driven tuning is allowed before freeze; any later change must be recorded with justification and separate analysis where needed.

For backlog/capacity, align offset conventions and time windows; distinguish offered versus achieved load, stable interval versus transient, catch-up/recovery versus final drain. Test instrumentation and correctness before load. For serverless, distinguish end-to-end request latency from function execution and platform billing, account for retry/timeout policy and verify cost meter/plan/region/currency and price date before estimates. Report actual cost separately from modelled cost, include errors and unmeasured/shared costs. If evidence cannot support the intended contrast, narrow conclusion rather than inventing significance. For publication figures/tables use academic-table-designer and document-visual-qa where installed. Record code/data changes through thesis-revision-manager if applicable.
