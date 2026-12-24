# Finite tests from clock counts

[Overview](../README.md) · [Clock theorem and notation](clock-windows.md) · [Tests for elapsed gaps](finite-data.md) · [Reproduction](../verification/README.md)

The [exact clock proof](clock-windows.md) uses a decay rate inferred from arbitrarily long records. There is also a finite experiment. Fix the source parameters, the positive clock width and an integer budget $`1\le n\lt n_{\rm clock}`$. Choose $`3n+1`$ distinct, sufficiently small positive weights $`z_i`$. Measure

```math
\begin{aligned}
G(t,z_i)&=\mathbb E[z_i^{N_+(t)}
  \mathbf1_{\{N_-(t)=0\}}],\\
t&=j\Delta,\qquad 1\le j\le n+2.
\end{aligned}
```

**Finite separation.** The maximum absolute error among these entries has a strictly positive infimum over all autonomous classical models with at most $`n`$ states. Rates can be arbitrarily large. One fixed model and one initialization must explain the whole table. The number of entries is a sufficient bound, and the margin need not be large.

**Measurement.** Use repeated runs from preparation. In each run read the two cumulative counts at the first $`n+2`$ clock boundaries. Every setting can be evaluated from these same data. A separate implementation needs only a pass flag per trial at a chosen duration and weight. Reject on any minus, and independently reject each plus with probability $`1-z_i`$. This uses all clicks even when their individual times and order are discarded. Keep settings passive and change them between trials in the flag implementation. A single occupied/empty flag does not perform this test.

## Choosing the settings

Use the polynomials $`D,U`$ in the [renewal calculation](clock-windows.md#the-observable-that-resolves-the-frequency) after any indicated cancellation. Their degrees are $`d`$ and $`d-1`$, with $`d=3`$ for nonzero frequency and $`d=2`$ for zero frequency with positive dephasing. The always-plus source has no smaller positive budget.

Take the weights in $`(0,1)`$ small enough that the real leading root $`\lambda_i`$ of $`D-z_iU`$ is simple, negative and strictly rightmost, as in the exact proof. For $`d=3`$ keep a nonreal pair with upper root $`c_i`$. For $`n\ge3`$ require in addition

```math
\mathrm{Im}\,c_i >
 (\lambda_i-\mathrm{Re}\,c_i)\cot(\pi/n).
```

This is possible by continuity. At zero weight the strict inequality reads $`w>\delta\cot(\pi/n)`$, exactly the violation at the chosen budget. Even for $`\delta=0`$, where the real parts agree at zero, the derivative calculation gives strict real dominance at small positive weights. Distinct settings cannot share any root because $`D,U`$ are coprime. For known parameters in the given regime one can try successively smaller rational weights, checking these strict conditions with certified root enclosures.

In the [full-period example](clock-windows.md#a-check-using-one-click) the budget 19 uses 58 weights and 21 boundaries. The [verification script](../verification/README.md) illustrates the conditions with $`z_i=i/5800`$ for $`1\le i\le58`$. Here is an analytic check for this whole set. Put $`r=kz/2\le1/400`$. In the shifted variable $`x=s+k`$ the cubic is

```math
(x-r)[(x+\delta)^2+w^2]-rx(x+\delta).
```

It changes sign between $`r`$ and $`2r`$, giving a real root $`a`$ there. The other two roots have average $`u=-\delta+r-a/2`$, which lies between $`-\delta`$ and zero. Write them as $`u\pm iv`$. Comparing the linear coefficient gives

```math
v^2=\delta^2+w^2-3\delta r-2au-u^2
  \ge w^2-3\delta r.
```

Thus the other roots are nonreal and $`a-u\lt0.505`$. Using $`\pi>3.14`$ and $`\cot(\pi/19)\lt19/\pi`$ gives a sector gap greater than 0.08 in frequency units. This is distinct from the probability margin in the theorem.

## From approximate grid data to limiting survival laws

Suppose a sequence of models of size at most $`n`$ approaches the table. Pad with unreachable states to size $`n`$. We may ensure proper survival laws by adding minus clicks that leave the state unchanged at a rate tending to zero. This multiplies survival by an exponential tending to one on the finite grid.

For each setting the classical survival is $`\alpha e^{H_i t}\mathbf1`$, where $`H_i=Q+z_iR_+`$. Pass to a common subsequence along which all the sampled substochastic matrices $`e^{H_i\Delta}`$ and initial rows converge. The limiting sampled sequences obey recurrences of order at most $`n`$ by Cayley–Hamilton. The target sequences have order at most three from the simple poles in the renewal transform. The difference is annihilated by the product of the two monic recurrence polynomials. The first $`n+3`$ entries agree, counting the automatic value one at time zero. Hence agreement holds at **every** positive clock boundary in the limit.

For each setting the absorption times are tight. Indeed, choose a late grid boundary with small target survival, then use convergence there and handle the finitely many earlier models separately. Take a further common subsequence of weakly converging laws. [Fixed-order phase-type closure](https://doi.org/10.1080/15326349308807279) gives a limiting phase-type law with at most $`n`$ transient states, allowing an atom at zero. This law has no atoms at positive times, hence matches all positive grid survivals. We do not require a common limiting generator for the different settings.

After removing unreachable states, the largest block Perron eigenvalue of each limiting representation equals $`\lambda_i`$ by the grid decay argument. It is a genuine pole of the continuous survival transform. A reachable block at that rate gives a positive lower bound proportional to $`e^{\lambda_i t}`$ for all sufficiently large $`t`$. Its Laplace integral diverges as real $`s`$ decreases to $`\lambda_i`$. A mass at zero changes neither argument. Every visible complex pole of this limit must satisfy the [generator sector](exact-state-count.md#lower-bound-from-the-observed-modes) relative to $`\lambda_i`$.

## Keeping the settings linked at unbounded rates

One cannot infer joint convergence of the rates from sampled survival. Instead keep a pair of polynomials for each approximating model. Its transform equals $`A(s,z)/B(s,z)`$, where

```math
\begin{aligned}
M&=sI-Q-zR_+,\\
B&=\det(M)/\det(I-Q),\\
A&=\alpha\,\mathrm{adj}(M)\mathbf1/\det(I-Q).
\end{aligned}
```

Their total degrees in $`(s,z)`$ are at most $`n-1`$ for $`A`$ and $`n`$ for $`B`$. We use fixed time units. For real $`s>0`$ the matrix $`X=(sI-Q)^{-1}R_+`$ is substochastic. The resolvent is nonnegative by integration of the silent semigroup, and $`R_+\mathbf1\le -Q\mathbf1`$ gives the row-sum bound. Factor

```math
B=\frac{\det(sI-Q)}{\det(I-Q)}
       \det(I-zX).
```

For each eigenvalue $`a`$ of $`Q`$, $`\mathrm{Re}\,a\le0`$, so the modulus of $`(s-a)/(1-a)`$ lies between $`\min(1,s)`$ and $`\max(1,s)`$ by squaring. Each eigenvalue of $`X`$ has modulus at most one. All determinants in this factorization are positive for $`0\lt z\lt1`$ by conjugate pairing and positivity on real eigenvalues. Consequently

```math
\begin{aligned}
B&\ge[\min(1,s)(1-z)]^n,\\
B&\le[\max(1,s)(1+z)]^n.
\end{aligned}
```

Also $`0\le A\le B/s`$ since survival is at most one. Interpolation on a fixed grid of $`n+1`$ positive $`s`$ values and $`n+1`$ weights in the open unit interval bounds every coefficient uniformly. Extract coefficient limits and cancel common polynomial factors, calling the reduced pair $`A_*,B_*`$. The denominator before cancellation was strictly positive on this domain even in the limit, so the reduced expression is defined there. At each selected weight it agrees with the limiting continuous survival transform. Indeed, the transforms converge there by bounded convergence against $`e^{-st}`$ using continuity at all positive times. This equality of rational functions on real $`s>0`$ identifies their poles everywhere.

## Excluding cancellations at the complex roots

The real poles force $`B_*(\lambda_i,z_i)=0`$ for all settings. Consider the polynomial obtained by clearing the denominator of the substitution.

```math
U(s)^n B_*(s,D(s)/U(s)).
```

Its degree is at most $`dn\le3n`$. Each monomial $`s^a z^b`$ with $`a+b\le n`$ contributes degree at most $`a+db+(d-1)(n-b)`$. There are $`3n+1`$ distinct real roots $`\lambda_i`$. Thus it vanishes identically and $`D-zU`$ divides $`B_*`$ by the [primitive-factor argument](clock-windows.md#how-one-real-pole-forces-the-other-roots). This contradicts the degree bound if $`n\lt d`$, covering also the quadratic case.

The remaining case has $`d=3`$ and $`n\ge3`$. The polynomial

```math
U(s)^{n-1} A_*(s,D(s)/U(s))
```

has degree at most $`3(n-1)`$ and is **nonzero**. Otherwise $`D-zU`$ would divide both reduced polynomials. It cannot vanish at all $`3n+1`$ distinct upper roots $`c_i`$, where $`U(c_i)\ne0`$. At some setting the denominator therefore vanishes at $`c_i`$ while the numerator does not. This actual complex pole of a limiting phase-type law violates the chosen sector. The contradiction proves finite separation without any bound on the rates.

## Certifying a margin and testing the source

Here is a terminating procedure for computable target data under the stated strict conditions. Scale time so that $`\Delta=1`$ and use rational weights. For any of the tilted subgenerators $`H`$ put $`q=-H\mathbf1`$. The absorption density $`f(t)=\alpha e^{Ht}q`$ obeys

```math
t f(t)=\int_0^t
 \sum_{a=1}^n (\alpha e^{Hu})_a
 (e^{H(t-u)}q)_a\,du\le n.
```

The semigroup property gives the equality. The first factor in each summand is at most one, and the second integrates to at most one as a density starting from state $`a`$. This also allows defective absorption laws.

Replace a duration $`t>0`$ by an independent Erlang time of shape $`L`$ and mean $`t`$. Integrating the semigroup over each of its exponential stages gives the rational approximation

```math
\alpha (I-tH/L)^{-L}\mathbf1.
```

The variance of that time is $`t^2/L`$. On durations at least $`t/2`$ survival has slope bounded by $`2n/t`$ in magnitude, and the mean absolute timing error is at most $`t/\sqrt L`$. The probability of shorter durations is at most $`4/L`$ by Chebyshev. Hence the uniform absolute error is at most $`2n/\sqrt L+4/L`$.

At integer step $`r`$, take $`L=r^2`$ and enclose every target entry in a rational interval of width at most $`1/r`$. Enlarge each interval on both sides by the uniform approximation error plus $`1/r`$. Ask whether a **single** classical initial row and rate matrices make all rational approximations land in these intervals. This is real polynomial feasibility, with the nonnegativity and conservation constraints of the [classical model](clock-windows.md#how-one-real-pole-forces-the-other-roots). The inverse matrices can be additional variables constrained by matrix multiplication. The inverses exist because each subgenerator has spectral bound at most zero.

Infeasibility certifies a margin of at least $`1/r`$. If feasible for arbitrarily large $`r`$, the corresponding exact survivals approach the table by the uniform bound, contradicting finite separation. Real quantifier elimination therefore gives a terminating certificate in principle. No efficient running time or useful uniform margin is asserted.

For a certified lower bound $`\eta>0`$, use independent preparations and accept the target when every empirical mean lies within $`\eta/2`$ of its target. With $`M=(3n+1)(n+2)`$ entries and $`N`$ runs per entry, Hoeffding and a union bound give error at most $`2M e^{-N\eta^2/2}`$ under the target or any fixed model in the smaller class. The same $`N`$ full count records can supply every entry. Dependence between entries of a record is harmless. A test based on successive windows in a single unrestarted trajectory would require separate control of dependence.
