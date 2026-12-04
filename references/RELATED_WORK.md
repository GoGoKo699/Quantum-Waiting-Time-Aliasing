# Related work

[Overview](../README.md) · [Model](../science/model.md) · [Exact state count](../science/exact-state-count.md) · [Finite data](../science/finite-data.md) · [Bibliography](references.bib)

## Spectral constraints on Markov models

The classical converse uses Runnenberg's spectral sector for finite conservative generators, presented as Theorem 9 in Davies. A Perron similarity reduces an irreducible block of a killed generator to this setting. O’Cinneide uses invariant polytopes and spectral poles to bound the order of continuous phase-type representations. His fixed-order weak closure theorem is the compactness ingredient in the finite-statistics proof. This project uses these results to infer state count from the visible poles of a marked and binned record, including aliasing and the integration within each bin. [Davies 2010](https://doi.org/10.1214/EJP.v15-733) · [O’Cinneide 1991](https://doi.org/10.2307/1427620) · [O’Cinneide 1993](https://doi.org/10.1080/15326349308807279).

Bounded coherence for classical stochastic oscillators and the significance of biased cycles have been studied in biochemical networks. Those results connect eigenvalues, network topology and driving affinity. This project counts the hidden states of any autonomous simulator compatible with detector statistics. The binning-dependent count and the holding-rate bound do not require a choice of network geometry or thermodynamic affinity. [Barato and Seifert 2017](https://doi.org/10.1103/PhysRevE.95.062409).

## Quantum and classical memory for a stochastic record

Fanizza, Lumbreras and Winter analyze the discrete-time FRDN processes introduced by Fox and Rubin, and Dharmadhikari and Nadkarni. Their damped oscillatory modes imply discrete hidden-state lower bounds via stochastic matrix eigenvalue restrictions. The present record is a renewal process produced by two continuous-time jumps with common reset. At rational sampled phases, a discrete-time source can use a fixed number of states even as the minimum continuous-time state count diverges. The comparison fixes the recorded output law while changing how the simulator advances time. [Fanizza, Lumbreras and Winter 2024, Section 2.3 and Appendix B](https://doi.org/10.1007/s00220-023-04913-4).

Elliott and Gu study memory efficiency for continuous-time renewal simulation using predictive memory entropy and also embed stochastic simulators as quantum trajectories. Here the quantum jump model gives a direct two-level construction. The classical resource is the number of internal states of an autonomous finite-state CTMC, and its exact threshold changes with the observer's binning. [Elliott and Gu 2018](https://doi.org/10.1038/s41534-018-0064-4) · [Elliott and Gu 2024](https://doi.org/10.1103/PhysRevA.109.022434).

Olamaei and coauthors bound classical first-tick fluctuations under memory constraints and search for quantum advantages in tick regularity. The unsigned total-click process here remains exactly Poisson. The witness instead uses correlation between a click's mark and its preceding interval. [Olamaei et al. 2026, preprint](https://arxiv.org/abs/2608.26240).

## The fluorescence sister problem

The unmarked fluorescence gap carries the dynamical signal through the survival law itself. Full-period samples can have two real modes even when their real exponential interpolation has a negative density near the origin. The fluorescence analysis gives the exact autonomous state count in this case by permitting an oscillatory survival term that vanishes on the sample grid. Lindqvist’s absorption and Coxian representations give the phase-type starting point for the two-state branch. [Sister comparison](../science/fluorescence-sister.md) · [Fluorescence proof](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/main/science/full-period-bins.md) · [Lindqvist 2023, §§2.1–2.3.1](https://doi.org/10.1007/s10985-022-09547-7).

## Finite-data certificate

Stochastic matrix embedding asks whether a known matrix is the exponential of a Markov generator. Substochastic roots play a related role in the finite-bin certificate, where the sampled hidden matrix itself is unknown. The proof combines nested polynomial relaxations on scalar marked histograms with Poissonization and closure of fixed-order phase-type laws. The resulting termination statement concerns infeasible budgets at fixed parameters. It provides neither an efficient algorithm for the general embedding problem nor uniform sample complexity as the parameters approach an indistinguishable case. [Davies 2010](https://doi.org/10.1214/EJP.v15-733) · [O’Cinneide 1993](https://doi.org/10.1080/15326349308807279).
