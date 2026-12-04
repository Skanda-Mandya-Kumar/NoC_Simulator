# NoC_Simulator

Mesh routing simulator. This is an educational baseline implementation in Python, not a hardware-validated simulator.

## Architecture

XY routing traverses horizontal coordinates first and vertical coordinates second, returning the complete path.

```mermaid
flowchart LR
 A[Workload or request] --> B[Architecture model]
 B --> C[State or timing result]
```

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/NoC_Simulator.git
cd NoC_Simulator
python demo.py
python -m unittest discover -v
```

## Example

```python
from model import xy_route
print(xy_route((0,0),(3,2)))
```

## Repository layout

- `model.py`: reference model and public API.
- `demo.py`: executable example; edit inputs to explore behavior.
- `test_model.py`: deterministic reference test.
- `docs/architecture.md`: broader planned architecture and metrics.
- `.github/workflows/tests.yml`: automated unit-test workflow.

## Limitations and future work

No queues, contention, virtual channels or cycle-level switching. No benchmark or hardware validation is claimed. The architecture document describes the broader intended scope, not implemented features.
