# NoC_Simulator

Educational Python architecture reference model.

## Architecture and algorithm

Source and destination → X hops → Y hops

```text
Source and destination → X hops → Y hops
```

## Run locally

Python 3.10 or newer; standard library only.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/NoC_Simulator.git
cd NoC_Simulator
python demo.py
python -m unittest discover -v
```

## Files and configuration

- model.py: simulation API; parameters are passed through constructors or functions.
- demo.py: example workload; modify its arguments to explore the model.
- test_model.py: deterministic reference test.
- docs/architecture.md: planned broader design.
- .github/workflows/tests.yml: CI test configuration.

## Scope and limitations

No contention, virtual channels or router timing. No benchmarking or hardware validation is claimed. Broader architecture features are planned, not implemented.
