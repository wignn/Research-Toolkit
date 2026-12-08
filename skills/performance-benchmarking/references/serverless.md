# Serverless / Azure Functions experiments

## Workload design
Define traffic patterns mathematically or via timestamp schedules: constant, bursty, ramp, periodic, or trace replay. If isolating arrival shape, match total scheduled volume, duration, payload/operation, deployment region, runtime version, code, plan and relevant config. Verify actual achieved volume, timestamp distribution, retries, concurrency and dropped generator work. A burst with equal mean rate may have different peak and idle intervals; quantify both.

Record hosting plan/SKU, scaling behavior and settings, instance limits, memory, timeout, deployment id, region, runtime/worker version, networking, dependencies and telemetry sampling. Keep environment reset/preconditioning explicit. If autoscaling is a natural mechanism under study, observe instance changes rather than claiming scaling was fixed when it wasn't.

## Cold starts and latency
Define cold start operationally using available evidence (e.g. runtime/instance initialization telemetry and invocation linkage). High latency alone does not establish cold start. Distinguish client end-to-end latency, queue time, execution duration and initialization where instrumentation supports it. Record HTTP failures and timeouts; validate telemetry sampling and clock alignment. Compare warm vs cold distributions only with a credible classifier; otherwise report classification unavailable.

## Cost
Consult current official pricing and billing documentation for the actual plan/region/date, because execution, provisioned capacity, grants, storage, networking and telemetry can differ. Separate actual Cost Management/billing exports from model estimates. State USD/IDR conversion date if used, grant assumptions, taxes and uncertainty; do not infer a bill solely from request count. Compare cost per successful request and total cost where meaningful. If a grant yields a zero observed incremental charge, show that separately from modeled marginal usage cost. A zero denominator is undefined.

## Validity
- Randomize/block run order, allow justified cooldown, log deployment/reset and background events. Shared cloud infrastructure may cause run-to-run variation.
- Synthetic workload provides a controlled experiment; real business representativeness requires evidence. Do not invent partner companies, production traces or before/after migration data.
- Use spend/time/concurrency limits and isolated test resources. Request explicit permission before creating billed resources or launching load. Report the external cost risk and teardown instructions.

Official starting points: https://learn.microsoft.com/azure/azure-functions/ and https://azure.microsoft.com/pricing/details/functions/ . Verify relevant pages and current effective prices before a numerical cost estimate.
