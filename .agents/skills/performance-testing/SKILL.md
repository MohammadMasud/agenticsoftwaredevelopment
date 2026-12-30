---
name: performance-testing
description: Measure software performance with a controlled, repeatable workload - establish a baseline, compare a change against it, check a latency or throughput target, or find a bottleneck - and report results with variability and the limits of what they show. Only against local or explicitly authorized test environments.
---

# Measure performance

A performance number is only meaningful with its workload, environment, revision and variability. The goal is a fair comparison or a clear answer to one question, not a big number.

## 1. Frame the question

Pick exactly one, and write it down:

- **Baseline:** how does it perform now?
- **Comparison:** is the change faster, slower or the same as the baseline?
- **Target check:** does it meet the requirement (for example p95 < 300 ms at 50 requests/s)?
- **Capacity:** at what load does it stop meeting the target?
- **Bottleneck:** where does the time or resource go?

Get the target from the requirements (`write-requirements` NFRs) or ask. Without a target, report numbers and don't call them good or bad.

## 2. Design the workload

- **Representative:** the real mix of operations (for example 80% reads, 15% searches, 5% writes), realistic payload sizes, and a data set of production-like size. An empty database is fast.
- **Load model:** closed (N concurrent users with think time) for user-facing flows; open (fixed arrival rate) for APIs and queues. Open models reveal queueing that closed models hide.
- **Shape:** warm-up period, then a steady state of at least a few minutes; add a step or ramp only for capacity questions.
- **Tooling:** use what the project already has. Otherwise a standard tool (k6, Gatling, JMeter, wrk, hey, Locust) or a micro-benchmark harness (JMH, pytest-benchmark, Benchmark.js) for code-level questions. Keep the script in the repo.

Write it up with [references/test-plan-template.md](references/test-plan-template.md).

## 3. Control the environment

- **Authorization:** only local machines or environments you were explicitly given for load testing. Never point load at production or shared environments, or at third-party APIs (stub them).
- **Same conditions** for baseline and change: same hardware, configuration, data set, flags and warm-up. Change one thing at a time.
- **Quiet machine:** no other heavy processes; note CPU, memory, instance type and versions.
- **Caches:** decide whether you're measuring warm or cold and do the same every run.
- Make sure the load generator isn't the bottleneck (check its CPU).

## 4. Run

- At least **3 runs** of each variant, alternated (A, B, A, B, ...) to spread out drift.
- Record per run: throughput, error rate, latency percentiles (p50, p95, p99, max), and resource use (CPU, memory, DB connections, GC pauses) on the system under test.
- Errors invalidate latency numbers: a fast error isn't a fast response. Report the error rate alongside.

## 5. Analyse

- Use **percentiles, not averages.** Report the spread across runs (min to max, or standard deviation).
- A difference smaller than the run-to-run spread is **not a difference.** Say "no measurable change" rather than "2% faster".
- For a bottleneck: profile under load (CPU profiler, flame graph, slow query log, `EXPLAIN`, APM traces), find the largest contributor, and confirm by changing it and measuring again.
- Watch for coordinated omission (a tool that stops sending while the server is slow under-reports latency); prefer tools that correct for it.

## Report

```
Question: <the one question>
Revision(s): <baseline sha> vs <change sha>    Environment: <hardware, config, data size>
Workload: <mix, load model, rate or users, duration, warm-up>    Script: <path>

| Variant | Throughput | Errors | p50 | p95 | p99 | CPU | Runs |
|---|---|---|---|---|---|---|---|

Result: <answer, with the spread: "p95 210-230 ms vs 205-240 ms: no measurable change">
Bottleneck (if asked): <component, evidence, suggested fix>
Limits: <what this doesn't show: production scale, network, other workloads>
```
