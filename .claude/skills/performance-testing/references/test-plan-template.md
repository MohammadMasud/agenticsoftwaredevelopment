# Performance test plan: <name>

**Question:** baseline | comparison | target check | capacity | bottleneck: <one sentence>
**Target:** <metric and threshold, with source>, or "none: report only"

## System under test
Revision(s): <sha>    Environment: <machine/instance, config, versions>    Authorized by: <who / which environment>
Data set: <size and how it was generated>    External dependencies: <stubbed / real test instances>

## Workload
| Operation | Share | Payload | Notes |
|---|---|---|---|
Load model: closed (<n> users, think time <s>) | open (<n> requests/s)
Warm-up: <duration>    Steady state: <duration>    Ramp (capacity only): <steps>
Tool and script: <tool, path in repo>

## Measurements
Throughput, error rate, p50/p95/p99/max latency, CPU, memory, <DB/queue/GC metrics>.
Runs: <n> per variant, alternated. Cache state: warm | cold.

## Pass / fail rule
<for a target check: e.g. "p95 < 300 ms and errors < 0.1% in every run">
