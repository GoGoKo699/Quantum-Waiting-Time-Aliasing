# Quantum Waiting-Time Aliasing

**How much classical memory does a qubit’s click record require?** At the same clock resolution, one way of recording the clicks needs **20 classical states** and another needs **2**.

The qubit precesses and dephases between clicks. Each click carries a plus or minus sign and resets the qubit. The unsigned process is Poisson. The sign depends on how long the qubit has been precessing.

Take click and dephasing rates of one half per unit time and angular frequency $`\pi`$. Compare two passive detectors.

| What the detector saves | Width 1 | Width 2 |
| --- | ---: | ---: |
| Each sign and the rounded-down duration since the previous click | 20 | 2 |
| The number of plus and minus clicks in each fixed clock window | 20 | 20 |

These are minimum state counts for exact simulation by an autonomous continuous-time Markov source. It may use arbitrary hidden transitions, state-dependent click rates and memory across clicks. It has no access to the detector’s clock.

## When does the clock hide the frequency?

**Elapsed gaps.** Start the timer anew at each click. Binning at width $`\Delta`$ leaves a frequency ambiguity. A classical simulator can replace the physical frequency $`\omega`$ with a slower oscillation and adjust its sign probabilities to match the integrals over the bins. [Gap model](science/model.md) · [Exact gap proof](science/exact-state-count.md)

**Clock windows.** Read both counters at fixed boundaries. Discard the arrival times and the order of signs inside each window. This preserves the classical state cost of the **full time-stamped record** for every $`\Delta>0`$. The proof uses just the cumulative counts at successive boundaries. Weighting each plus click and rejecting runs with a minus reveals a family of decay rates. One simulator must reproduce them all. [Clock proof and one-click example](science/clock-windows.md)

For either rule, call the required frequency $`u`$. For clock counts use $`u=|\omega|`$. For elapsed gaps use

```math
u=\min_{\ell\in\mathbb Z}
\left|\omega-2\pi\ell/\Delta\right|.
```

The dephasing rate $`\delta`$ and this frequency give the exact cost.

| Parameter regime | Minimum classical states |
| --- | ---: |
| $`u>0`$ and $`\delta>0`$ | $`\lceil\pi/\arctan(\delta/u)\rceil`$ |
| $`u>0`$ and $`\delta=0`$ | No finite realization |
| $`u=0`$ and $`\delta>0`$ | 2 |
| $`u=0`$ and $`\delta=0`$ | 1 |

A biased cycle attains the oscillatory finite bound. Using only unmarked counts always takes one state for this source.

## What a finite experiment can show

For the elapsed gaps at width 1, the first three differences between plus and minus probabilities have signs $`+,-,+`$. No two-state continuous-time model can give those signs. Errors of up to 0.00851 per signed entry preserve them. A two-state discrete model given an external tick at every bin boundary can reproduce the full width-1 record. [Gap witnesses and detector errors](science/finite-data.md) · [Discrete comparison](science/exact-state-count.md#the-same-binned-law-with-a-discrete-update)

For fixed clock windows, choose any budget $`n`$ below the exact count. From repeated preparations, read the first $`n+2`$ boundaries and compute bounded scores at $`3n+1`$ chosen weights. These means have positive separation from all models of that size even without a cap on rates. The [finite test and certificate](science/clock-tests.md) give a way to bound the margin. The required number of runs can be large.

## Sister result on fluorescence gaps

A driven emitter’s unmarked arrival gaps retain the oscillation. Binning over complete periods gives exact classical counts from one to four states. When the two-real-mode interpolation has a negative density at zero, a damped sine can restore a valid waiting law while vanishing at all bin boundaries. [Quantum Fluorescence Markov Cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost) · [Compare the records and reproduce the two examples](science/fluorescence-sister.md)

## Read and reproduce

- [Scientific context and attribution](references/RELATED_WORK.md)
- [Phase-type bridge](learning/PHASE_TYPE_BRIDGE.md) and [30 project milestones](learning/MILESTONES.md)
- [Verification commands, expected results and limits](verification/README.md)

```bash
python -m pip install -r verification/requirements.txt
python verification/verify.py --self-test
python verification/verify_clock.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
