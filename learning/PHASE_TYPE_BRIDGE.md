# From phase-type waiting laws to clock resolution

The selected educational anchor is **Bo Henry Lindqvist, _Phase-type models for competing risks, with emphasis on identifiability issues_**, *Lifetime Data Analysis* **29**, 318–341 (2023). The version of record first appeared online on 8 February 2022. Read §2.1 on the absorption-time model, §3.1 through equation (17) on labelled absorption and the beginning of §3.2 on when two representations describe the same data. [Publisher full text](https://doi.org/10.1007/s10985-022-09547-7)

## Read the time and label together

Imagine watching a system until it first exits. You can record when the exit happened and which of two exits it used without seeing its intermediate states. Lindqvist calls the exit label a *cause*. Here it is the outcome of a monitored qubit jump or the corresponding classical emission. A classical model can enter a fictitious absorbing state on each exit to account for one wait. Its physical post-click reset or state change determines the initial distribution of the next wait.

| Source notation | Project notation and meaning |
|---|---|
| Transposed initial distribution $`\mathbf p'`$ | $`\alpha`$, the row distribution of the hidden state immediately after the preceding click or at preparation |
| Transient block $`\mathbf Q`$ | $`Q`$, the subgenerator that propagates surviving probability between clicks and accounts for loss into both exits |
| Columns of rate matrix $`\mathbf L`$ | $`r_+,r_-`$, the statewise rates of emitting the two labels |
| Absorption time and cause | Physical elapsed wait $`t`$ and mark $`\sigma`$, then recorded as $`(J,\sigma)`$ with $`J=\lfloor t/\Delta\rfloor`$ |

The identity $`r_++r_-=-Q\mathbf 1`$ expresses probability conservation if the two exits are included. The row $`\alpha e^{Qt}`$ records where the hidden state can be at time $`t`$ while the click is still outstanding. Its row sum is the probability of no click through time $`t`$. Multiplying by $`r_\sigma`$ gives the density of a click with mark $`\sigma`$ at that time. [Model and conventions](../science/model.md)

## Follow the calculation through one bin

Because the same generator runs in every elapsed-time bin, define the survival transition $`P=e^{Q\Delta}`$ and the within-bin exit column $`v_\sigma=\int_0^\Delta e^{Qu}r_\sigma\,du`$. The observed mass is then

```math
\Pr(J=j,\sigma)=\alpha P^j v_\sigma.
```

The two factors have different roles. The powers of $`P`$ propagate all probability still waiting at the start of the bin. The final column integrates every way the specified mark can occur during the bin. This makes it possible to compare models whose probabilities differ between bin boundaries and agree on the resulting complete observed record. [Binned mark law and classical model](../science/model.md)

## Recover the constraint on hidden dynamics

The same histogram can have several hidden representations. The spectral question is which modes every representation must have. Summing the two marked laws gives the survival tail and bounds the Perron eigenvalue of each reachable generator block. Taking the difference keeps the qubit's decaying oscillation. A pole in its generating function forces an eigenvalue of $`P`$. Lifting that eigenvalue back to $`Q`$ leaves an ambiguity by integer multiples of $`2\pi/\Delta`$ in frequency.

Those observations lead to the project-specific steps. The continuous-time sector bound requires sufficiently many states to support the visible frequency at the given damping. A biased cycle realizes the shortest compatible frequency, and a change in its mark probabilities compensates for integrating over a full bin. At half-period resolution a discrete-time model can alternate between two states on the observer's bin clock. At the same resolution a two-state autonomous continuous-time generator has only real eigenvalues and cannot alternate that way. [State-count proof and constructions](../science/exact-state-count.md)

## Turn window counts into an absorption time

Read Lindqvist §3.1, especially the subdensity in equation (17), a second time. An exit now means the **first rejected click**. Imagine that every minus rejects a run and every plus survives independently with probability $`z`$. The recorder acts after the click and has no influence on the source. A surviving plus can move the hidden state, so the rate *column* for its sign is insufficient. Use the entire transition matrix $`R_+`$, including the destination.

Restoring accepted transitions to the silent block gives

```math
\begin{aligned}
H_z&=Q+zR_+,\\
-H_z\mathbf1&=r_-+(1-z)r_+.
\end{aligned}
```

The second line lists the total exit rate at each state. When absorption is certain this is exactly the transient-block calculation from §2.1, now for a different observable. Even if a competitor can escape rejection forever, the same row sum $`\alpha e^{H_z t}\mathbf1`$ gives survival. Conditional on a given pair of counts, the probability of surviving is zero if a minus occurred and otherwise $`z^{N_+}`$. This translates clock data to a family of absorption problems for one common source.

Try two checks. At zero weight only silence survives and the qubit reveals just its Poisson rate. At small positive weights its real decay rate changes. All these rates must be roots of a single characteristic polynomial in decay and weight. Follow the [factor argument](../science/clock-windows.md#how-one-real-pole-forces-the-other-roots) to see how that condition forces a complex pair even when a full period fits inside every clock window. Then use [finite count tests](../science/clock-tests.md) to see why independently fitting each weight loses the state-count guarantee. These steps are specific to the detector problem.

## From a real sampled mode to a waiting density

For the fluorescence sister problem, read Lindqvist §§2.1–2.3.1 on the absorption-time model, its equivalent representations and the two-stage Coxian chain in Figure 1. A two-stage Coxian chain starts in its first stage, which can emit an arrival or take a silent transition to the second stage. In an autonomous simulator, both routes can reset the hidden state at the arrival. [Lindqvist, publisher full text](https://doi.org/10.1007/s10985-022-09547-7)

The sampled survival of the emitter determines the mass in each unmarked gap bin by differencing consecutive samples. At full-period resolution one can fit two real exponentials to those samples. Take the negative derivative of that fit at zero to test the implied initial exit rate. One fluorescence example gives a valid Coxian rate of $`1/14`$. Another gives $`-1/4`$ and requires a different continuous-time interpolation. Trace how an oscillatory term can leave the sampled survival unchanged and yield an admissible four-state absorption model. [Sister comparison](../science/fluorescence-sister.md)

## Decide what a measured histogram can certify

In the half-period example the first three signed bin masses have signs positive, negative, positive. Any two-state continuous-time model has a second-order recurrence with nonnegative eigenvalues. Its first two signs force the third nonpositive, giving a certificate with a positive error margin. For larger state budgets the argument requires fixed-order phase-type closure and a recurrence to connect finite-histogram distance to a limiting waiting law. These tools and the state-count proof go beyond the absorption model in the anchor. [Finite-data analysis](../science/finite-data.md) · [Proof dependencies and attribution](../references/RELATED_WORK.md)

Use the [30-milestone map](MILESTONES.md) to follow the reasoning from the physical reset through the full resolution comparison.
