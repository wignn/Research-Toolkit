# Kafka and streaming experiments

Use only if the project involves streaming. Verify exact API behavior from project version/docs; examples below are metric definitions, not a claim about all Kafka APIs.

## Stage contracts
Distinguish offered/scheduled rate, broker acknowledgment rate, delivered-to-application rate, terminal application decision rate and commit rate/position. In-order completion is a stronger condition than count of completed messages. Reconcile via stable event IDs, partition, offset and terminal decision (accepted/rejected/error), not timestamp alone.

For a single partition with consistent next-position coordinates and contiguous completion, let H be an explicitly defined broker end position for the chosen visibility, R next read position, D next contiguous terminal-decision position, C committed next position. Then:
- read lag = H - R;
- processing backlog = H - D (includes unread and delivered-but-not-finalized, by this convention);
- committed lag = H - C;
- delivered but not finalized = R - D, if definitions and monotonic ordering permit.

Offsets can have gaps (transactions, compaction, control records, resets); subtraction is an offset distance, not necessarily exact message count. If visibility/end semantics differ, negative deltas or out-of-order completion occur, investigate before aggregating. Sum across partitions only under compatible units and visibility. Report per-partition distribution as needed. A commit means stored position, not necessarily durable business side effects unless the design ensures that.

## Workload and correctness
- Freeze original tick dataset and manifest (symbol, broker/source if applicable, UTC range, records, checksum, preprocessing version). Preserve valid repeated quotes; distinguish exact duplicate records from legitimate updates. State audit policy and integer scale/rounding.
- Use identical replay order and workload schedules for comparable modes; report actual rates, epochs, consumer starting offsets and reset behavior.
- For quote calculations, verify bid/ask ordering, spread = ask - bid, midpoint definition and rounding, integer overflow, bucket time basis, close policy, ties, missing and late ticks. Validate fixtures against known expected outputs. Use project specification if it differs and flag disagreement.
- For consumer modes (e.g. validation vs validation plus spread/mid/OHLC), keep deserialization, error policy, commit settings, batching and input identical unless they are explicit treatments. Verify that sink/storage is not an unintended confounder.

## Capacity and recovery
- Stable regime: define acceptable backlog trend, latency and error criteria across a steady observation window and repeated runs. Backlog can fluctuate; a single nonzero value is not proof of overload.
- Surge: define onset/end, baseline rate, surge rate/duration, backlog peak and recovery criteria. Recovery/drain definitions must come from the study: e.g. recovery starts when backlog begins sustained decline; drain time ends at a defined zero/tolerance target. Do not substitute another definition silently.
- Example: producer schedules 2,000/s, broker acknowledges 1,200/s, consumer completes 1,200/s. This alone cannot establish the consumer's maximum capacity; upstream may limit the load.
- Report latency endpoints for read, process/done and commit separately; polling/batching can contribute to commit latency without changing work latency.

Primary sources to consult as needed: https://kafka.apache.org/documentation/ and https://docs.rs/rdkafka/ (select actual release). The URLs are not evidence of a particular version's behavior until inspected.
