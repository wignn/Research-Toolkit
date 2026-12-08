# Computer-science consistency traps

Examples here are illustrative and not assumed to be the active topic.

## Streaming / Kafka
- Producer scheduled rate, broker-acknowledged rate, application read rate, terminal completion rate, and committed position measure different stages. Equal observed broker and consumer throughput does not establish maximum consumer capacity if upstream is limiting.
- State whether lag measures delivery, processing completion, or commit. Offset definitions must use one consistent convention (next position versus last processed). With in-order next positions, `high_watermark - read_position`, `high_watermark - contiguous_done_position`, `high_watermark - committed_position` can represent three different backlogs; verify high-watermark semantics, gaps, partitions and transaction isolation. Do not treat sparse offset differences as exact event counts without verifying.
- Identical replay, one partition and one consumer support controlled comparison only for that configuration. Mode differences in validation, batching, commits or storage can confound computation comparison.
- OHLC/mid/spread definitions, event time vs processing time, tie handling, empty buckets, out-of-order inputs, integer scale and overflow must be aligned across implementation and prose.

## Serverless / Azure Functions
- Equal request volume does not imply equal arrival pattern. Match duration, payload, deployment region, runtime, hosting plan, memory and scaling settings where possible; measure actual achieved arrival process and confounders.
- Define response latency, errors/timeouts, cold-start classification, execution duration and cost source. A modeled price is not an observed bill. Do not claim per-request charges are identical across hosting plans without current evidence.
- A synthetic workload can answer a controlled question without a partner; do not claim it represents a particular company or production distribution unless supported by data.

## Other studies
- Rancang bangun: artifact implementation is not evaluation; define acceptance criteria and evidence. ML: prevent train/test leakage; compare on same splits; avoid tuning against final test data. Surveys: define sampling, population, measurement validity and nonresponse bias.
- Every result needs a unit, denominator, scenario, measurement window and appropriate limitation. Avoid equating statistical significance with practical importance.
