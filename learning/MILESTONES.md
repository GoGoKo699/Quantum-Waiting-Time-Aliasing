# Waiting-time aliasing in 30 milestones

The first 12 milestones build the physical and statistical model, from a single click to a complete autonomous simulation task. The remaining 18 follow the measured oscillation into the state lower bound, the matching construction and the finite-data tests. This allocation gives separate room to the pole argument and the cycle that attains it, then joins them through a single detector-resolution experiment.

Read Bo Henry Lindqvist’s [phase-type bridge](PHASE_TYPE_BRIDGE.md) alongside the classical probability milestones. The [model](../science/model.md), [state-count theorem](../science/exact-state-count.md) and [finite-data analysis](../science/finite-data.md) give the full derivations.

## Background and preliminaries

### M01 The record of one click

**Central question.** What does the observer actually record?  
**Understanding target.** Identify the elapsed time since the preceding click and the binary mark at the current click. Identify which part of the process the observer never sees.  
**Prerequisites.** None.  
**Conceptual connection.** A mark describes the current exit. The time describes the path leading to it, even though that path is hidden.  
**Sources.** [Physical experiment](../science/model.md) · [Bridge](PHASE_TYPE_BRIDGE.md#read-the-time-and-label-together)

### M02 Exponential waits and unmarked clicks

**Central question.** What does a state-independent click hazard imply?  
**Understanding target.** Explain how a constant hazard $`k`$ gives survival $`e^{-kt}`$ and an exponential waiting density.  
**Prerequisites.** M01.  
**Conceptual connection.** Knowing all unmarked wait probabilities still leaves the relative likelihoods of the two exit labels undetermined.  
**Sources.** [Unmarked timing](../science/model.md)

### M03 The fixed qubit reset

**Central question.** How can the marks vary while all clicks reset the same state?  
**Understanding target.** Explain how $`L_\pm=\sqrt{k}|+\rangle\langle\pm|`$ extracts the transverse sign and prepares $`|+\rangle`$ in either branch.  
**Prerequisites.** M01, M02.  
**Conceptual connection.** The fixed state after each click makes successive time–mark pairs independent and identically distributed.  
**Sources.** [Monitored qubit](../science/model.md)

### M04 Precession and decay

**Central question.** Which dynamical variable survives into the mark?  
**Understanding target.** Read $`e^{-\delta t}\cos(\omega t)`$ as the transverse expectation of the reset qubit after an interval $`t`$. Account for both phase rotation and loss of contrast.  
**Prerequisites.** M03.  
**Conceptual connection.** Pairing the real cosine with its complex exponential makes it possible to track a spectral mode from the qubit to the record.  
**Sources.** [No-click evolution](../science/model.md)

### M05 Binning the elapsed time

**Central question.** What changes when the detector keeps only an elapsed-time bin?  
**Understanding target.** Compute a bin probability by integrating the joint density over $`[j\Delta,(j+1)\Delta)`$. Distinguish this operation from evaluating the density at the bin’s left edge and from subtracting rounded absolute timestamps.  
**Prerequisites.** M01, M02, M04.  
**Conceptual connection.** A bin changes both the visible phase increment and the measured amplitude of an oscillation.  
**Sources.** [Detector convention](../science/model.md) · [Within-bin integration](PHASE_TYPE_BRIDGE.md#follow-the-calculation-through-one-bin)

### M06 Internal states and transition rates

**Central question.** What may a finite-state continuous-time simulator do between clicks?  
**Understanding target.** Relate a time-homogeneous generator’s off-diagonal entries to jump rates. Count hidden clock phases as states when they belong to the simulator.  
**Prerequisites.** M01, M02.  
**Conceptual connection.** Continuous-time autonomy lets the model carry time information internally through its current state. An externally supplied tick or elapsed-time input defines a different simulator.  
**Sources.** [Classical comparison class](../science/model.md) · [Phase-type bridge](PHASE_TYPE_BRIDGE.md)

### M07 Survival in a transient block

**Central question.** How do we represent paths that have yet to emit a click?  
**Understanding target.** Interpret the entries of $`\alpha e^{Qt}`$ as joint probabilities of a hidden location and survival through $`t`$. Use the row sum to recover the total survival.  
**Prerequisites.** M06.  
**Conceptual connection.** The generator’s loss of row mass is physical emission. This connects the hidden spectrum to an observable survival tail.  
**Sources.** Lindqvist §2.1 in [the bridge](PHASE_TYPE_BRIDGE.md#read-the-time-and-label-together) · [No-event generator](../science/model.md)

### M08 Two labelled exits

**Central question.** How does a classical model assign the mark at a click?  
**Understanding target.** Use nonnegative exit columns $`r_+,r_-`$ and the identity $`r_++r_-=-Q\mathbf1`$. Recover a marked density by multiplying the surviving row by its matching exit column.  
**Prerequisites.** M01, M07.  
**Conceptual connection.** Different partitions of the same total exit rate preserve the unmarked law and alter the marked law.  
**Sources.** Lindqvist §3.1 and equations (16)–(17) in [the bridge](PHASE_TYPE_BRIDGE.md#read-the-time-and-label-together) · [Marked classical rates](../science/model.md)

### M09 The sampled survival matrix

**Central question.** How can every time bin use the same propagation rule?  
**Understanding target.** Derive $`\alpha P^j v_\sigma`$ from the semigroup property with $`P=e^{Q\Delta}`$ and the mark exit column integrated over one bin.  
**Prerequisites.** M05, M07, M08.  
**Conceptual connection.** The observer sees a discrete sequence whose propagator must come from continuous-time evolution. This property will restrict the allowed sequence.  
**Sources.** [Within-bin calculation](PHASE_TYPE_BRIDGE.md#follow-the-calculation-through-one-bin) · [Classical model](../science/model.md)

### M10 Scalar sequences and matrix modes

**Central question.** What can a sequence of probabilities reveal about an unseen matrix?  
**Understanding target.** Relate a scalar sequence $`\alpha P^j v`$ to its rational generating function and to the linear recurrence given by the characteristic polynomial of $`P`$.  
**Prerequisites.** M09.  
**Conceptual connection.** Observed poles force matrix modes. A contribution that vanishes at all bin boundaries can still change the continuous-time density, as the fluorescence sister’s damped sine demonstrates.\
**Sources.** [Spectral argument](../science/exact-state-count.md) · [Finite-data recurrence](../science/finite-data.md) · [Fluorescence sister](../science/fluorescence-sister.md)

### M11 The ambiguity in frequency

**Central question.** Which continuous-time eigenvalues produce the same discrete eigenvalue?  
**Understanding target.** Use the exponential map to recover decay from modulus, while frequency is fixed up to an integer multiple of $`2\pi/\Delta`$. Find the smallest magnitude compatible frequency.  
**Prerequisites.** M04, M05, M09, M10.  
**Conceptual connection.** The detector’s bin width changes the least frequency any hidden continuous-time mechanism must realize.  
**Sources.** [Aliased spectral modes](../science/exact-state-count.md)

### M12 The autonomous simulation question

**Central question.** What conditions must a simulator satisfy to match the experiment?  
**Understanding target.** State the target joint law, the absence of external elapsed-time access for the simulator and the hidden state count being minimized. Explain why one-interval agreement is necessary and a common reset makes agreement sufficient for the entire renewal record.  
**Prerequisites.** M01–M11.  
**Conceptual connection.** This joins reset dynamics, detector postprocessing and the admissible simulator class into one operational problem.  
**Sources.** [Full model](../science/model.md) · [Exact state frontier](../science/exact-state-count.md)

## Narrative and innovation

### M13 The oscillation in the signed bins

**Central question.** Which observable keeps the qubit’s oscillation?  
**Understanding target.** Take the difference of the two marked-bin masses. Integrate the damped mode and identify the complex one-bin factor multiplying its geometric progression.  
**Prerequisites.** M04, M05, M08, M10.  
**Conceptual connection.** Summing the labels keeps the exponential survival law. Subtracting the labels supplies the additional dynamical mode.  
**Sources.** [Analytic bin masses](../science/model.md) · [Binned spectral modes](../science/exact-state-count.md)

### M14 Full-period and half-period modes

**Central question.** Does the oscillation disappear when its two complex branches coincide?  
**Understanding target.** At a full-period alias identify a positive real sampled mode. At a half-period alias identify a negative real sampled mode. Check that the real within-bin coefficient remains nonzero in both cases.  
**Prerequisites.** M11, M13.  
**Conceptual connection.** A negative sampled eigenvalue still needs a nonzero continuous-time imaginary part. The sign change is visible even though the sampled value is real.  
**Sources.** [Aliasing and real-mode cases](../science/exact-state-count.md)

### M15 The survival bound on hidden rates

**Central question.** Can a hidden sector decay more slowly than the total waiting law?  
**Understanding target.** Explain why a reachable block with a slow Perron mode contributes a positive survival term that cannot be canceled by other blocks.  
**Prerequisites.** M02, M07, M10, M12.  
**Conceptual connection.** The unmarked timing curve bounds the real part of the leading eigenvalue even though its mark contrast has been discarded.  
**Sources.** [Reachability and survival constraint](../science/exact-state-count.md)

### M16 From surviving dynamics to a conservative generator

**Central question.** How does a transient block inherit a theorem for conservative chains?  
**Understanding target.** Use the positive Perron eigenvector to similarity-transform a Perron-shifted block into a conservative generator. Track the horizontal shift of the lifted eigenvalue.  
**Prerequisites.** M06, M10, M15.  
**Conceptual connection.** Subtracting the decay of the block exposes the damping available to the oscillatory mode relative to the leading survival.  
**Sources.** [Perron shift](../science/exact-state-count.md)

### M17 The sector gives the state lower bound

**Central question.** How many classical states are required for the visible mode?  
**Understanding target.** Apply the finite-state continuous-time sector bound to relate frequency, residual damping and block size. Use the least-magnitude alias to obtain the lower bound on the whole simulator.  
**Prerequisites.** M11, M13–M16.  
**Conceptual connection.** The same detector record supplies both the oscillatory spectral mode and the survival constraint needed to place it in the sector.  
**Sources.** [Converse theorem](../science/exact-state-count.md) · [Spectral attribution](../references/RELATED_WORK.md)

### M18 A cycle realizes the required mode

**Central question.** Which small Markov chain can rotate and damp a visible harmonic?  
**Understanding target.** On an $`n`$-cycle compute the first harmonic’s real decay from the sum of clockwise and counterclockwise rates, and its frequency from their difference. Explain why the sector inequality is the exact condition for both rates to remain nonnegative.  
**Prerequisites.** M11, M16, M17.  
**Conceptual connection.** A geometric obstruction on possible eigenvalues becomes a concrete feasibility condition on physical transitions.  
**Sources.** [Biased-cycle construction](../science/exact-state-count.md)

### M19 Correct the full-bin amplitude

**Central question.** Why does choosing the right phase increment leave one more adjustment?  
**Understanding target.** Compare the bin integrals of the original and aliased frequencies. Explain how their complex ratio corrects the mark response and why its modulus permits valid mark probabilities.  
**Prerequisites.** M05, M13, M14, M18.  
**Conceptual connection.** Correcting the bin amplitude takes the construction from matching a spectral mode to matching each observed probability.  
**Sources.** [Marks and bin matching](../science/exact-state-count.md)

### M20 Reach equality for the whole record

**Central question.** How does the cycle reproduce more than a single scalar statistic?  
**Understanding target.** Join the signed-bin match to the total Poisson mass, recover both mark laws, and use the same reset after every click to match the entire sequence.  
**Prerequisites.** M02, M08, M12, M18, M19.  
**Conceptual connection.** The number of cycle sites is simultaneously sufficient by construction and necessary by the sector bound.  
**Sources.** [Attainment proof](../science/exact-state-count.md)

### M21 State counts at zero aliased frequency

**Central question.** At full-period binning, when is one state enough?  
**Understanding target.** Explain why a remaining decaying contrast requires two real modes when $`\delta>0`$ and how a symmetric two-state switch supplies them. Recover the constant mark bias when $`\delta=0`$.  
**Prerequisites.** M09, M13, M14, M19, M20.  
**Conceptual connection.** Binning can erase the relative phase advance while retaining its damped envelope. Compare the two real marked modes here with the fluorescence sister’s unmarked survival. The derivative of its real interpolation determines whether the Coxian construction is available.\
**Sources.** [Zero-alias cases](../science/exact-state-count.md) · [Coxian bridge and comparison](PHASE_TYPE_BRIDGE.md#from-a-real-sampled-mode-to-a-waiting-density)

### M22 A nonzero alias without dephasing

**Central question.** Can a finite autonomous continuous-time model sustain undamped oscillation relative to survival?  
**Understanding target.** Use the survival bound and sector inequality to show that no finite autonomous continuous-time model works at $`\delta=0`$ and nonzero alias. Compare with the zero-alias case in M21.  
**Prerequisites.** M14, M15, M17, M21.  
**Conceptual connection.** The exponential lifetime remains finite and uninformative about this state cost. The undamped phase relative to that lifetime is decisive.  
**Sources.** [Zero-dephasing cases](../science/exact-state-count.md)

### M23 What an external bin clock buys

**Central question.** How can a two-state discrete-time process reproduce the half-period record?  
**Understanding target.** Use continuation and exit probabilities per bin, a damped alternation between two states and a common reset at each exit. Identify the external clock used to update the state.  
**Prerequisites.** M06, M09, M14, M20.  
**Conceptual connection.** The same observed sequence can have a small discrete-time realization and a much larger autonomous continuous-time realization.  
**Sources.** [Discrete-time comparison](../science/exact-state-count.md)

### M24 The same qubit at two resolutions

**Central question.** Why do two choices of bin width give a 20-to-2 contrast?  
**Understanding target.** Hold $`k=\delta=1/2`$ and $`\omega=\pi`$ fixed. Compute the alias for $`\Delta=1`$ and for $`\Delta=2`$, and apply the correct state-count formula to each.  
**Prerequisites.** M17, M20–M23.  
**Conceptual connection.** Both records come from the same physical dynamics. The different classical state requirements follow solely from the observation model.  
**Sources.** [Worked resolution example](../science/exact-state-count.md) · [Numerical replication](../verification/README.md)

### M25 A two-state exclusion from three bins

**Central question.** Can a measured alternation certify extra states without fitting rates?  
**Understanding target.** Derive the second-order recurrence for a two-state continuous-time simulator. Show why the first two signs, positive then negative, force a nonpositive third entry. Connect the target’s third magnitude to an explicit error margin.  
**Prerequisites.** M10, M14, M23, M24.  
**Conceptual connection.** Exact exclusion from the full law becomes a finite-data statement about three observable means.  
**Sources.** [Three-bin witness](../science/finite-data.md)

### M26 A positive finite-bin gap at larger budgets

**Central question.** Can an undersized simulator approach the target arbitrarily closely on every useful bin?  
**Understanding target.** Follow the reduction to absorption conditional on a chosen mark. Explain how a finite window of $`n+3`$ bins controls recurrence matching and how fixed-order weak closure turns a hypothetical convergent sequence into a prohibited realization.  
**Prerequisites.** M08, M10, M15, M17, M25.  
**Conceptual connection.** Exact state exclusion remains informative for finite-resolution statistics, even when the classical rates are unbounded. The argument gives a positive gap without a practical high-order margin.  
**Sources.** [Fixed-order robustness](../science/finite-data.md) · [Phase-type closure attribution](../references/RELATED_WORK.md)

### M27 Certifying a histogram gap

**Central question.** How can the positive gap from M26 be converted into a sample bound?  
**Understanding target.** Explain why allowing arbitrary substochastic substeps gives progressively tighter finite relaxations. Relate a certified positive distance in any of these relaxations to the number of events needed to resolve the gap.  
**Prerequisites.** M03, M25, M26.  
**Conceptual connection.** Replacing refined substeps by exponential holding times connects the relaxed models back to autonomous generators. Exact state count, the number of bins and the number of recorded clicks are distinct resources.  
**Sources.** [Substep certificate and statistical test](../science/finite-data.md#a-terminating-certificate-from-substochastic-roots)

### M28 Compare the predictions that can be checked

**Central question.** Which parts of the result can be reproduced with direct numerical checks?  
**Understanding target.** Compare analytically integrated qubit masses and propagated classical masses. Include half-period, full-period and nonprincipal-frequency cases when exercising the formula. Use the sister verifier to reproduce the two-state and four-state fluorescence models at full-period binning.\
**Prerequisites.** M13, M19–M25.  
**Conceptual connection.** Numerical agreement checks a construction and its parameter conventions. The lower bound relies on the proof quantifying over hidden generators.  
**Sources.** [Verification commands](../verification/README.md) · [Theorem](../science/exact-state-count.md) · [Full-period fluorescence examples](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/main/verification/verify_full_period.py)

### M29 Read the scope of the experiment

**Central question.** Which changes to the detector and simulator could change the inference?  
**Understanding target.** Explain why a symmetric mark flip attenuates contrast, why a missed click can still reset the qubit, and how bounded timing error moves mass across bin edges. Distinguish the resulting perturbation estimates from assumptions used in the exact full-law count.  
**Prerequisites.** M03, M05, M12, M24–M27.  
**Conceptual connection.** The binned record can support a model-class statement once the relevant observation and autonomy assumptions have been fixed.  
**Sources.** [Model boundaries](../science/model.md) · [Detector-error analysis](../science/finite-data.md#detector-errors-and-the-scope-of-the-test)

### M30 The complete state-count argument

**Central question.** How can the same autonomous qubit certify different classical state counts?  
**Understanding target.** Explain the progression from the marked waiting law to the necessary sampled eigenvalue, the sector lower bound, the matching cycle, and the finite-resolution witness. State what the discrete comparison reveals about access to an external clock.  
**Prerequisites.** M12, M17, M20–M29.  
**Conceptual connection.** Observable mark–time correlations, detector resolution and simulator autonomy jointly determine the exact state threshold. Experimental certification also depends on the distance from the undersized model class.  
**Sources.** [Model](../science/model.md) · [State frontier](../science/exact-state-count.md) · [Finite-data witness](../science/finite-data.md) · [Prior work](../references/RELATED_WORK.md)
