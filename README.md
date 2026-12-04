# Quantum Waiting-Time Aliasing

**How many hidden classical states does it take to reproduce the time-stamped output of one qubit?** The answer can change from 20 to 2 when the same detector record is binned at twice the width.

A qubit precesses and dephases between clicks. The two click outcomes both reset it to the same state. Click times alone form a Poisson process. The correlation between the elapsed time and the click outcome reveals the damped oscillation. We keep the click outcome and the bin of each elapsed interval.

## Exact state count

Let $`\omega`$ be the angular precession frequency, $`\delta`$ the transverse dephasing rate, and $`\Delta`$ the elapsed-time bin width. Define the resolved angular frequency

```math
\Omega=\min_{\ell\in\mathbb Z}
\left|\omega-2\pi\ell/\Delta\right|.
```

The minimum number of hidden states in an autonomous continuous-time Markov model is as follows. The model may use state-dependent marked click rates and arbitrary hidden transitions. Its only memory is its internal state.

| Parameter regime | Minimum number of classical states |
| --- | ---: |
| $`\Omega>0`$ and $`\delta>0`$ | $`\left\lceil\pi/\arctan(\delta/\Omega)\right\rceil`$ |
| $`\Omega>0`$ and $`\delta=0`$ | No finite realization |
| $`\Omega=0`$ and $`\delta>0`$ | 2 |
| $`\Omega=0`$ and $`\delta=0`$ | 1 |

The converse extracts an oscillatory mode from the marked histogram and constrains its frequency using the spectrum of a continuous-time Markov generator. A biased cycle achieves the bound. Its click probabilities compensate for the different within-bin phase of the aliased oscillation.

## Sister result on fluorescence gaps

A driven emitter’s unmarked arrival gaps retain the oscillation. Binning over complete periods gives exact classical counts from one to four states. When the two-real-mode interpolation has a negative density at zero, a damped sine can restore a valid waiting law while vanishing at all bin boundaries. [Quantum Fluorescence Markov Cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost) · [Compare the records and reproduce the two examples](science/fluorescence-sister.md)

## What a finite record can show

Set the click rate and dephasing rate to one half in inverse time units, and set the precession frequency to $`\pi`$. The exact state count is 20 for bins of width 1 and 2 for bins of width 2. A two-state model with a discrete-time update at each bin boundary reproduces the full width-1 record.

At width 1, the first three differences between the positive- and negative-click probabilities have signs $`+,-,+`$. A two-state continuous-time model cannot produce those signs, regardless of its rates. The signs survive signed-bin errors of up to 0.00851 per entry. For any fixed state budget below the exact threshold, finitely many bin probabilities have a positive separation from that model class. The [finite-data proof](science/finite-data.md) gives an explicit two-state error margin and a procedure for testing larger budgets.

## Read and reproduce

- [Physical model and observation rules](science/model.md)
- [Exact state count and matching constructions](science/exact-state-count.md)
- [Finite-data witnesses and detector errors](science/finite-data.md)
- [Scientific context and attribution](references/RELATED_WORK.md)
- [Verification commands and scope](verification/README.md)
- [Phase-type bridge](learning/PHASE_TYPE_BRIDGE.md) and [30 project milestones](learning/MILESTONES.md)

```bash
python -m pip install -r verification/requirements.txt
python verification/verify.py --self-test
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
