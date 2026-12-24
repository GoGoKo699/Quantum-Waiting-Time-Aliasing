# Waiting-time aliasing in 30 milestones

The first 12 milestones build the physical source and the two observation rules. M13–M23 develop the elapsed-gap theorem and its matching cycle. M24–M30 compare the two detectors, recover the physical frequency from count data and turn the state bound into a finite test.

Use the [bridge to Bo Henry Lindqvist’s review](PHASE_TYPE_BRIDGE.md) alongside the classical probability milestones. The [model](../science/model.md), [state-count theorem](../science/exact-state-count.md) and [clock theorem](../science/clock-windows.md) connect to separate finite tests for [gaps](../science/finite-data.md) and [counts](../science/clock-tests.md).

## Background and preliminaries

### M01 The record of one click

**Central question.** What does the observer actually record?  
**Understanding target.** Describe one time-stamped, signed click. Explain what is kept when the timer restarts on every click and what is kept when two counters are read on a fixed clock.\
**Prerequisites.** None.  
**Conceptual connection.** A physical click contributes a labelled gap to one record and a unit increment to a sign counter in the other.\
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
**Conceptual connection.** The fixed state after each click makes successive time–mark pairs independent and identically distributed. A clock boundary alone gives no fresh preparation.\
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
**Conceptual connection.** Two consecutive gaps shorter than one clock window may sum to more than its width. Thus two zero gap bins do not determine the first window’s counts.\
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
**Conceptual connection.** Row sums specify the two sign rates. To propagate through a marked click, also specify the destination-state probabilities.\
**Sources.** Lindqvist §3.1 and equations (16)–(17) in [the bridge](PHASE_TYPE_BRIDGE.md#read-the-time-and-label-together) · [Marked classical rates](../science/model.md)

### M09 The sampled survival matrix

**Central question.** How can every time bin use the same propagation rule?  
**Understanding target.** Derive $`\alpha P^j v_\sigma`$ from the semigroup property with $`P=e^{Q\Delta}`$ and the mark exit column integrated over one bin.  
**Prerequisites.** M05, M07, M08.  
**Conceptual connection.** The observed gap sequence uses the silent propagator. For a clock window with intervening clicks the propagator must also account for accepted transitions.\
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
**Conceptual connection.** For one sampled mode the clock width changes the smallest compatible frequency. A family of weighted counts can impose additional constraints.\
**Sources.** [Aliased spectral modes](../science/exact-state-count.md)

### M12 The autonomous simulation question

**Central question.** What conditions must a simulator satisfy to match the experiment?  
**Understanding target.** State each target record and the hidden state count to minimize. Explain why agreement on one gap and a common reset suffice for the renewal record. Identify what remains hidden at a fixed clock boundary.\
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
**Conceptual connection.** For gaps the signed histogram supplies the oscillatory mode while the unsigned survival bounds the leading decay. For clock counts a joint polynomial will supply both.\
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
**Conceptual connection.** Using the physical frequency with mark correction one matches the entire time-stamped process. This also gives an upper bound for any passive grouping of its clicks.\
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
**Conceptual connection.** A full-period elapsed bin can hide the undamped phase completely. Later compare this one-state limit with the clock-count obstruction.\
**Sources.** [Zero-dephasing cases](../science/exact-state-count.md)

### M23 What an external bin clock buys

**Central question.** How can a two-state discrete-time process reproduce the half-period record?  
**Understanding target.** Use continuation and exit probabilities per bin, a damped alternation between two states and a common reset at each exit. Identify the external clock used to update the state.  
**Prerequisites.** M06, M09, M14, M20.  
**Conceptual connection.** The same observed sequence can have a small discrete-time realization and a much larger autonomous continuous-time realization.  
**Sources.** [Discrete-time comparison](../science/exact-state-count.md)

### M24 The same qubit at two resolutions

**Central question.** Why do elapsed bins give a 20-to-2 contrast?\
**Understanding target.** With $`k=\delta=1/2`$ and $`\omega=\pi`$, compute the aliases for widths one and two. At width two, condition on a single Poisson event in a fixed window to predict its sign. Compare with the two-state elapsed model.\
**Prerequisites.** M05, M17, M20–M23.\
**Conceptual connection.** The one-event calculation rejects one specific simulator for the clock task. A general exclusion needs to cover every hidden generator.\
**Sources.** [Gap example](../science/exact-state-count.md) · [Clock example](../science/clock-windows.md#a-check-using-one-click) · [Reproduction](../verification/README.md)

### M25 What three elapsed bins certify

**Central question.** Can measured signs exclude a whole state budget?\
**Understanding target.** Derive the second-order recurrence of a two-state continuous-time source. Show that positive then negative forces the third signed mass to be nonpositive. Compute the margin at width one and identify how mark flips and missed detections enter the error analysis.\
**Prerequisites.** M03, M10, M14, M23, M24.\
**Conceptual connection.** A fixed sign pattern gives an explicit margin. Larger state budgets may require a general argument about closure of phase-type laws.\
**Sources.** [Three-bin witness](../science/finite-data.md#three-bins-exclude-two-autonomous-states) · [Detector errors](../science/finite-data.md#detector-errors-and-the-scope-of-the-test)

### M26 A pass flag from two counters

**Central question.** How can the observer study survival without recording times?\
**Understanding target.** Reject on a minus and accept each plus independently with probability $`z`$. Condition on the counts to recover the pass probability. Explain why a passing click still resets the qubit and why the classical transient matrix is $`Q+zR_+`$.\
**Prerequisites.** M03, M07–M09, M12, M24.\
**Conceptual connection.** The relevant absorption time is the first rejection. A matrix of marked transitions preserves the destination information needed to follow the run after each accepted click.\
**Sources.** [Absorption bridge](PHASE_TYPE_BRIDGE.md#turn-window-counts-into-an-absorption-time) · [Counting statistic](../science/clock-windows.md#the-observable-that-resolves-the-frequency)

### M27 A family of real decay rates

**Central question.** Which feature of the qubit can a coarse clock recover without phase ambiguity?\
**Understanding target.** Condition on the first click and keep the passing plus branch to derive the renewal transform. Track the three denominator roots as the weight leaves zero. Derive the real-root and conjugate-pair slopes, and check why the real root leads even at zero dephasing.\
**Prerequisites.** M02–M04, M10, M15, M26.\
**Conceptual connection.** The logarithmic decay rate on the grid fixes a genuine real eigenvalue of every classical realization. A positive Perron contribution survives any degeneracy among reachable blocks.\
**Sources.** [Renewal transform and roots](../science/clock-windows.md#the-observable-that-resolves-the-frequency) · [Perron argument](../science/clock-windows.md#how-one-real-pole-forces-the-other-roots)

### M28 The polynomial that restores the frequency

**Central question.** Why must a simulator carry the original oscillation even at full periods?\
**Understanding target.** Substitute $`z=D/U`$ into the classical characteristic polynomial. Use coprimality to force the common factor. At zero weight recover the physical pair and bound every relevant silent block by continuity from positive weights. Apply the sector and the unbinned cycle.\
**Prerequisites.** M11, M15–M20, M22, M27.\
**Conceptual connection.** The degree of a polynomial counts modes. The geometry of its roots can force many more states in a positive realization.\
**Sources.** [Common factor and sector](../science/clock-windows.md#how-one-real-pole-forces-the-other-roots) · [Counting literature](../references/RELATED_WORK.md#inverse-counting-statistics)

### M29 Finite evidence at unbounded rates

**Central question.** Could a sequence of faster and faster models evade a finite clock test?\
**Understanding target.** Use the initial survival one and $`n+2`$ positive boundaries to extend agreement by recurrence. Explain the role of fixed-order weak closure at each weight. Trace how normalized transform coefficients keep the weights linked and why $`3n+1`$ settings prevent cancellation of every upper root.\
**Prerequisites.** M07, M10, M15, M25–M28.\
**Conceptual connection.** Compactness of sampled kernels alone can lose continuous-time constraints. The phase-type limits retain them, while the shared numerator and denominator prevent independent fits across settings.\
**Sources.** [Elapsed-gap closure](../science/finite-data.md#a-positive-finite-bin-separation-at-every-subthreshold-budget) · [Clock-count closure](../science/clock-tests.md#from-approximate-grid-data-to-limiting-survival-laws) · [Cancellation test](../science/clock-tests.md#excluding-cancellations-at-the-complex-roots)

### M30 From an exact count to a detector test

**Central question.** What would a finite collection of runs establish about memory?\
**Understanding target.** Compare the elapsed-gap substep certificate with the clock test based on Erlang observation times. Derive the uniform timing bound, then turn a certified probability margin into a repeated-preparation guarantee. Explain why a frequency gap is insufficient as a sample-size estimate.\
**Prerequisites.** M12, M17, M20–M29.  
**Conceptual connection.** At width two the same qubit needs two states for gap bins and twenty for window counts. Certifying either claim requires the specified detector, autonomy assumptions and enough data to resolve a probability difference.\
**Sources.** [Gap certificate](../science/finite-data.md#a-terminating-certificate-from-substochastic-roots) · [Clock certificate](../science/clock-tests.md#certifying-a-margin-and-testing-the-source) · [Numerical scope](../verification/README.md) · [Attribution](../references/RELATED_WORK.md)
