# Network on chip

Status: planned architecture; implementation and validation pending.

## Data flow

```text
Traffic source → injection queue → routers → destination
```

## Metrics

Latency, throughput, congestion.

## Validation strategy

Use deterministic synthetic workloads, hand-computed reference cases, boundary tests and reproducible parameter sweeps. Distinguish modeled estimates from hardware measurements. Document assumptions and unsupported features before reporting results.
