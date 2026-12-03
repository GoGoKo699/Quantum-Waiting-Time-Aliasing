# What finite records can certify

[Overview](../README.md) · [Model](model.md) · [Exact state count](exact-state-count.md) · [Related work](../references/RELATED_WORK.md)

## Three bins exclude two autonomous states

At $`k=\delta=1/2`$, $`\omega=\pi`$, $`\Delta=1`$, the signed bin probabilities are $`s_j=b(-r)^j`$ with

```math
b=\frac{1+e^{-1}}{2(1+\pi^2)},\qquad r=e^{-1}.
```

For any two-state classical generator Q, both eigenvalues of $`P=e^{Q\Delta}`$ are positive real numbers u and v. Indeed the discriminant of a two-by-two Metzler matrix is $`(Q_{11}-Q_{22})^2+4Q_{12}Q_{21}\ge0`$. The Cayley–Hamilton identity therefore forces any signed sequence $`a_j=\alpha P^j(v_+-v_-)`$ to satisfy

```math
a_2=(u+v)a_1-uv\,a_0.
```

It cannot have signs positive, negative, positive in the first three bins. A one-state model is included by padding with an unreachable state. Consequently every model with at most two states differs from the target by at least

```math
m=br^2=0.00851559747593\ldots
```

in at least one of the first three signed probabilities. No bound on the rates or on the total waiting law of the alternative is required. The three-bin test certifies more than two states. The exact count 20 uses the full ideal law.

To estimate $`s_j`$, score an interval as its sign if it lands in bin j, and zero otherwise. From a sample of N clicks compute three signed sample means. Accept the positive–negative–positive witness when all three are within $`m/2`$ of the target values. For a renewal target, Hoeffding and a union bound give error at most $`6e^{-Nm^2/8}`$. The same bound controls false positives for a proper fixed-generator two-state source, even when successive intervals are correlated. Conditional on the past, each predictive mean uses the same matrices $`P,v_\pm`$ with a possibly different initial row. The average of these predictive means is attainable with the averaged row and obeys the two-state recurrence. Martingale Hoeffding bounds the observed sample average around that predictive average. Each click supplies three correlated scores. The union bound does not need independence across scores.

## A positive finite-bin separation at every subthreshold budget

Fix ideal parameters, and let n be a positive integer strictly below the exact threshold. No lower bounds on mark rates and no upper bounds on transition rates are assumed. The first $`d=n+3`$ bins, including the two mark probabilities in each, have positive distance in the maximum norm from the class of n-state continuous-time Markov models. The constant here depends on n and the qubit parameters.

First, consider the plus-conditioned waiting-time law of any classical source for which plus eventually occurs with positive probability in the interval. Let h be the vector of probabilities of eventually exiting with a plus mark. On states with $`h_i>0`$, diagonal similarity by $`\mathrm{diag}(h)`$ gives the killed generator conditioned on exiting with the plus mark, with initial row proportional to $`(\alpha_i h_i)_i`$. To verify the construction, restrict Q to the positive-h states. Then $`Qh=-r_+`$ there, so the conditioned generator has row sums $`-(r_+)_i/h_i`$ and gives density $`\alpha e^{Qt}r_+/\Pr(+)`$, the proper conditional law. Thus it is a phase-type distribution, an absorption-time law with at most n transient states.

This conditioned target alone excludes n states. Its bin sequence is proportional to $`p_j^+`$ and has a nonvanishing oscillatory mode $`\nu`$ when $`\Omega>0`$. Its tail is bounded by a constant times $`\mu^j`$ because $`\Pr(J\ge j,+)\le\Pr(J\ge j)=\mu^j`$. The reachable-block survival argument in the [exact proof](exact-state-count.md#lower-bound-from-the-observed-modes) uses only this upper bound and still yields $`s(B)\le-k`$. It then excludes n by the same sector. At $`\Omega=0`$ and $`\delta>0`$, the conditional sequence has two distinct real modes, which rules out the sole subthreshold budget, one state. These arguments also hold with an atom at time zero in the phase-type model. One may drop bin zero and apply the same argument to the positive-time transient component.

To prove finite separation, suppose a sequence of n-state sources fits the first d bins arbitrarily well in both marks. Take a convergent subsequence of their initial rows, sampled substochastic matrices P, and nonnegative exit vectors $`v_\pm`$. These parameters belong to a compact set. The limit predicts $`q_j^\pm=\alpha P^jv_\pm`$ for every j. Each predicted sequence obeys the characteristic recurrence of P, of degree n, and each target sequence has a recurrence of degree at most three. Their difference is annihilated by the product of those two monic recurrence polynomials. Agreement in the first $`n+3`$ entries forces agreement on all entries in both marks. In particular the approximating joint bin laws converge entrywise to a normalized target, so the unbinned waiting-time distributions are tight and the plus probabilities converge to the target plus probability. The plus-conditioned unbinned laws are therefore tight too.

Take a weakly convergent subsequence of the conditioned laws. Fixed-order phase-type laws are weakly closed when an atom at time zero is allowed. The limit has no atoms at positive bin boundaries, so its binned probabilities equal the target's conditioned probabilities. The preceding sector argument then gives a contradiction. This proof supplies existence of a margin at fixed parameters and fixed n. It does not give its scaling as n grows or the damping or visibility changes. [O’Cinneide, *Triangular order of phase-type distributions*](https://doi.org/10.1080/15326349308807279).


## An explicit spectral margin when the click rate is small

The sampled eigenvalues of any n-state killed generator belong to the following set for n at least three.

```math
{\cal S}_n=\{0\}\cup
\left\{e^{-a+i\theta}:|\theta|\le\pi,\ a\ge|\theta|\tan(\pi/n)\right\}.
```

This follows by applying the Perron shift in each irreducible block and using $`s(B)\le0`$. For one or two states take $`\mathcal S_n=[0,1]`$. If the oscillatory target mode $`\nu`$ lies outside $`\mathcal S_n`$, put $`d_\nu=\mathrm{dist}(\nu,\mathcal S_n)>0`$. Let $`\chi`$ be the characteristic polynomial of the competitor's sampled matrix P. Each root has modulus at most one, so the sum of the absolute coefficients of $`\chi`$ is at most $`2^n`$, and $`|\chi(\nu)|\ge d_\nu^n`$.

At Nyquist write $`s_j=b\nu^j`$ with b real. The signed record satisfies a lower margin on the first $`n+1`$ bins.

```math
\max_{0\le j\le n}|s_j-a_j|\ge |b|(d_\nu/2)^n.
```

The null sequence is annihilated by $`\chi`$ in the shift operator. Applying this recurrence to the target gives residual $`b\chi(\nu)`$ at the first entry. For nonreal $`\nu`$, write $`s_j=2\mathrm{Re}(B\nu^j)`$ with $`B=k I_\omega/2`$. Apply the same recurrence at the first two entries. With $`V=B\chi(\nu)`$, the residuals are $`2\mathrm{Re}(V)`$ and $`2\mathrm{Re}(\nu V)`$. Solving these two real linear equations for V gives $`|\mathrm{Im}(\nu)V|\le|\nu|\,|\mathrm{Re}(V)|+|\mathrm{Re}(\nu V)|`$. Consequently

```math
\max_{0\le j\le n+1}|s_j-a_j|
\ \ge\
\frac{2|\mathrm{Im}\nu|\,|B|}{1+|\nu|}(d_\nu/2)^n.
```

For the $`k=\delta=1/2`$ example, this spectral margin is positive through n=10. Retuning only the click rate to $`k=0.01`$ retains the exact threshold 20 and makes this criterion positive through n=19. The spectral margins can be small even when positive.

## A terminating certificate from substochastic roots

A sequence of finite polynomial feasibility problems can certify a positive lower bound on the preceding distance. For a dyadic integer $`L=2^r`$, choose an n-state substochastic matrix R, nonnegative exit vectors $`w_\pm`$ with $`w_++w_-=(I-R)\mathbf1`$, and a probability row $`\alpha`$. Fit the first $`d=n+3`$ bins in both signs with

```math
q_{j,L}^\pm=\alpha (R^L)^j
\left(\sum_{a=0}^{L-1}R^a\right)w_\pm.
```

All actual continuous-time models occur in this relaxation by taking $`R=e^{Q\Delta/L}`$ and $`w_\pm`$ as the integrated sign-exit vectors for that length. The fit sets are compact. The dyadic fit sets are nested because two substeps combine into the single step $`R^2`$ with exits $`(I+R)w_\pm`$.

For some finite L, exact fitting is impossible for a subthreshold n. Otherwise take exact fits at increasing dyadic L. By the same recurrence argument, these fit every bin, with total absorption probability one. In each fitted discrete chain let $`K_L\ge1`$ be the absorption step and retain its mark. Its grouped bin is $`\lfloor(K_L-1)/L\rfloor`$ and has the exact target law. Hence $`K_L/L`$ is tight. Replace each step by an independent exponential wait of rate $`L/\Delta`$, and preserve all its transitions and exits. The resulting CTMC has killed generator $`(L/\Delta)(R-I)`$ and mark-exit rates $`(L/\Delta)w_\pm`$, with n transient states. The sum of its waits differs from $`\Delta(K_L-1)/L`$ by a quantity tending to zero in probability. Conditional on $`K_L\le ML`$, its mean difference is $`\Delta/L`$ and the conditional variance is at most $`M\Delta^2/L`$. Tightness handles the complementary event.

Conditioning on plus preserves this convergence in probability because the plus probability is fixed and positive. A weak subsequential limit of the conditioned Poissonized waits is phase-type with at most n states, possibly with an atom at zero. At every positive bin edge the limit is continuous. The grouped step times and the Poissonized times then have the same limiting bin probabilities, so the limit fits the conditioned target. The sector excludes it. That proves finite termination.

At the first infeasible L the compact fit set has strictly positive distance from the target. For computable target parameters, enclosing the bin probabilities in shrinking rational boxes and checking feasibility by real polynomial quantifier elimination gives a certified lower bound. Dovetail increasing L and increasing precision rather than waiting on a feasible level. The certificate has no promised efficiency or useful worst-case scale. If its lower bound is $`\eta>0`$, use the first d bins of joint mark frequencies. A trial can be right-censored at $`d\Delta`$ when only these bins are needed, with a recorded zero feature vector if there is no click. A fixed source with arbitrary history-dependent initial state again has an average predictive feature vector attainable under its fixed generator. Applying bounded martingale concentration to the $`2d`$ indicator features and testing against the target yields a sample sufficient of order $`\eta^{-2}\log(d/\beta)`$ for error probability $`\beta`$. A fresh trial after censoring requires a new preparation boundary. For a continuously sampled source, later trials ordinarily start at the next click.

## Detector errors and the scope of the test

### Mark and reset errors

An independent probability f of flipping the recorded sign multiplies the signed record by $`1-2f`$. A fixed postclick state with transverse Bloch component $`\zeta=\mathrm{Tr}(X\rho)+i\mathrm{Tr}(Y\rho)`$ further multiplies the complex harmonic by $`\zeta`$. The total Poisson rate remains k provided the effects of the monitored jumps still sum to kI. With a nonreal sampled mode, any nonzero combined contrast preserves the exact state count. At a real sampled mode the oscillatory term is observable precisely when $`\mathrm{Re}[(1-2f)\zeta I_\omega]\ne0`$. If that expression vanishes, the bin marks are balanced and a one-state model generates the record. At $`\delta=\Omega=0`$ a single state always suffices. The cycle adjusts its mark rule by the same contrast and phase and remains valid since $`|\zeta|\le1`$.

More generally, if each reset state conditioned on the history has trace distance at most e from $`|+\rangle\langle+|`$ and the between-click dynamics is unchanged, data processing bounds the next marked-bin total variation error by e. Each signed score consequently changes its predictive mean by at most $`2e`$. This estimate holds without exact renewal for the imperfect source.

### Bounded elapsed-time readout error

Suppose the detector records $`t'=\max(0,t+\xi)`$ with $`|\xi|\le a<\Delta/2`$ and keeps the sign. Bins can differ only when the true waiting time lies within a of a positive boundary. For the exponential waiting-time law of the ideal source, each signed mean changes by at most

```math
\ell_a=\sum_{h=1}^{\infty}\Pr\!\left(|T-h\Delta|\le a\right)
=\frac{2\sinh(ka)}{e^{k\Delta}-1}.
```

This bound requires a perturbation of measured elapsed times and preserves event order. If each endpoint timestamp is perturbed and pairing is preserved independently, replace a by twice the endpoint error bound. No exponential-tail assumption on the null is needed if the test uses the actual value of $`t'`$ together with its error bar: bracket each true-bin score by its possible values over the interval of elapsed times. Then the confidence set for true scores remains valid for an arbitrary null. The loss of power under the ideal target is controlled by its mass near boundaries, now with distance at most $`2a`$. This guard-band procedure needs access to the measured elapsed time and the stated error bound, beyond a bin index alone.

### Independent missed clicks

Let p be the probability of retaining each click, independent of its time and sign, with $`0\lt p\le1`$. A missed click still resets the qubit. The rate of total recorded clicks is $`q=pk`$ and missed resets occur at rate $`u=(1-p)k`$. A recorded gap accumulates a geometric number of physical gaps. Conditional on no retained click before t, the time since the last missed reset either equals t with probability $`e^{-ut}`$ or has age density $`u e^{-ux}`$ for $`0\lt x\lt t`$. It follows that the recorded signed density is

```math
q e^{-qt}\mathrm{Re}\left[
\frac{u}{\delta+u-i\omega}
+\frac{\delta-i\omega}{\delta+u-i\omega}\,
e^{(-\delta-u+i\omega)t}
\right].
```

If the denominator vanishes, the conditional sign mean is one. A resolved mode $`\Omega>0`$ persists whenever $`\omega\ne0`$. For the merged Nyquist mode, the real part of the oscillatory bin coefficient is nonzero: the factor $`1-\nu`$ is positive and the real part of $`(\delta-i\omega)/[(\delta+u-i\omega)(k+\delta-i\omega)]`$ has strictly positive numerator $`\delta(\delta+u)(k+\delta)+\omega^2(k+\delta+u)`$ after multiplication by the conjugate denominator. The sector argument therefore gives the same lower bound with damping $`\delta+u`$ and click rate q. This is a lower bound after thinning. The ideal unbinned simulator, when finite, can be thinned using the same rule to give a finite upper bound. A cycle at the reduced state count must also realize the induced constant sign bias, so the lower bound alone does not give equality.

For finite data, coupling the first physical and first retained click after the boundary gives total variation at most $`1-p`$ relative to the ideal full record of one interval, and signed-bin discrepancy at most $`2(1-p)`$. This estimate conditions on a retained observation boundary when sampling the retained record. Independent thinning of a classical source keeps the same internal state count, with missed marked transitions treated as hidden ones. A two-state null remains subject to the three-bin sign constraint.

For the worked three-bin witness, let $`e_{\rm tot}`$ bound the combined signed-score perturbation from its ideal target. If $`e_{\rm tot}\lt m`$, a test centered on the ideal vector with threshold $`(m+e_{\rm tot})/2`$ separates this perturbed target from a two-state null. Hoeffding bounds each of the two errors by $`6\exp[-N(m-e_{\rm tot})^2/8]`$, under the sampling and calibration assumptions above. If null elapsed-time measurements are also perturbed, use the score intervals from the guard-band procedure. State-count certification near a vanishing alias or contrast can require more data even while the ideal mathematical count stays fixed.

For example, take the half-period setup and retain each click with $`p=0.8`$, then flip each retained sign with probability $`0.1`$. The first three signed masses are approximately $`(0.04546628,-0.01512007,0.00663892)`$. If this target's elapsed-time errors have absolute bound $`0.001`$, bound each score change using only its own positive bin edges and the exponential rate $`q=0.4`$. The resulting minimum sign margin stays above $`0.00603`$. The benchmark requires the actual numbers of flips and misses only through their rates and independence. It can be reproduced without Monte Carlo sampling. [Verification](../verification/README.md).
