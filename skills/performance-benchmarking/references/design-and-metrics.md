# Experimental design and metrics

## Freeze before main runs
| Field | Required definition |
|---|---|
| Research question | Population/configuration and exact contrast |
| Unit | Request/event, independent run, or deployment; distinguish observation from replication |
| Workload | Arrival model (open/closed), shape, seed, volume, duration, payload and achieved rate |
| Treatments | Factors and levels, baseline; confirm actual configuration |
| Controls | Hardware/VM, runtime, network, region, dependencies, dataset, measurement windows |
| Outcome | Primary metric, units, denominator, timestamps, exclusions |
| Replication | Count, randomization/block, pairing key, reset/cooldown, stopping rule |
| Validity | Confounders, generator capacity, instrumentation overhead, clocks, failure handling |
| Provenance | Commit/config hashes, raw logs, tool versions, UTC timestamps and analysis version |

## Metric contracts
- Throughput: completed work / stated elapsed seconds. Distinguish scheduled, admitted, started, completed, failed and acknowledged work. For run windows, define whether backlog crosses boundaries; counts need not have a strict ordering in an arbitrary window.
- Latency: end timestamp minus start timestamp for one defined stage; specify monotonic or synchronized clock, sampling, success/failure inclusion and timeout handling. Cross-host subtraction requires verified clock sync and uncertainty. A negative latency is not silently repaired.
- Percentiles: p95 means approximately 95% of the measured distribution is at or below that value; p99 targets a more extreme tail. Neither is intrinsically a stricter SLA absent thresholds. Specify estimator (nearest rank, interpolation, histogram) and sample count. Percentile estimates become noisy when the tail has few samples.
- CPU: clarify process vs host, sampling period and normalization (e.g. 100% per core vs aggregate). Memory: RSS vs heap/working set; sample interval, median/peak and scope. GC/cache/background activity may affect measurements.
- Reliability: error rate with denominator; timeouts, retries and duplicates reported separately. Do not treat retry attempt as new business event unless metric is attempt-based.
- Cost: currency, billing period, pricing snapshot, components, free grant/account assumptions, tax and bill vs estimate. Report per successful request if relevant, with zero-denominator handling.

## Test validity gates
1. Correctness fixture passes; instrumentation timestamps/IDs reconciled.
2. Load generator reaches intended schedule without unintended backpressure; document achieved arrival trace.
3. Baseline stable enough under defined conditions; pilot identifies configuration boundaries.
4. Main design fixed; independent runs and failures logged. Do not discard unfavorable valid runs.
5. Analysis reproduces from raw evidence and includes uncertainty, scope and deviations.

For open-loop latency, track scheduled arrival as well as actual send time where possible to expose generator delays/coordinated omission. Closed-loop may be appropriate for a closed user model but can conceal queueing under overload if interpreted as fixed-rate load.
