# Counting signs in fixed clock windows

[Overview](../README.md) · [Physical model](model.md) · [Elapsed gaps](exact-state-count.md) · [Finite count tests](clock-tests.md)

A detector opens at preparation and reads two counters every $`\Delta`$ seconds. Each click increments the counter for its sign. The detector retains the multiplicities, discards every arrival time and forgets which sign came first. The counter readings have a fixed clock, but the source has no access to it. **The minimum number of classical states is the same as for the full time-stamped record at every positive window width.**

## Two ways to lose timing information

Use the [same qubit and autonomous classical competitors](model.md) as for elapsed gaps. Both start from an identified preparation boundary, with the qubit in its usual reset state. In the elapsed-gap experiment a new clock starts at each click and the observer keeps the sign and the integer part of the gap in units of $`\Delta`$. Here a click does nothing to the laboratory clock. For example, from preparation two successive gaps of $`0.7\Delta`$ both have elapsed bin zero, yet the second click is in the next clock window. Two gaps of $`0.3\Delta`$ also have elapsed bin zero and put both clicks in the first window.

Write $`N_+(t),N_-(t)`$ for the sign totals from preparation to time $`t`$. The target is the law of the full sequence of count pairs over consecutive windows. The lower bound already follows from the separate distributions of the cumulative pair at $`t=j\Delta`$ for the positive integers $`j`$. A single fixed observation duration, an occupied/empty flag or an unsigned count is a different specification. In particular the unsigned counts are Poisson and require just one state.

## Exact state cost

Let $`w=|\omega|`$. For click rate $`k>0`$ and any $`\Delta>0`$ the minimum state count $`n_{\rm clock}`$ is

```math
\begin{cases}
\lceil\pi/\arctan(\delta/w)\rceil
 & w>0,\ \delta>0,\\
\infty & w>0,\ \delta=0,\\
2 & w=0,\ \delta>0,\\
1 & w=\delta=0.
\end{cases}
```

For example take $`k=\delta=1/2`$, $`\omega=\pi`$ and $`\Delta=2`$. At this full period, rounding each elapsed gap permits a two-state model. Clock counts require twenty. With zero dephasing at the same period, the contrast is one state versus no finite model.

**Attainment.** Use the [cycle construction](exact-state-count.md#a-cycle-attains-the-bound) with the physical frequency $`\omega`$ and mark correction one. This choice reproduces the instantaneous conditional sign mean, and each click resets the cycle. Thus the entire timed process agrees before the counts are formed. For zero frequency, a symmetric two-state switch of rate $`\delta/2`$ starting at the plus state gives the correct decaying contrast. If also $`\delta=0`$, all clicks have plus sign.

## The observable that resolves the frequency

Choose a number $`0\lt z\lt1`$. From the counts compute the bounded mean

```math
G(t,z)=\mathbb E\big[z^{N_+(t)}
 \mathbf1_{\{N_-(t)=0\}}\big].
```

Equivalently, reject a trial on any minus click and independently let each plus click pass with probability $`z`$. Then $`G`$ is the probability of surviving this passive test through time $`t`$. Even an accepted click resets the physical qubit. Different values of $`z`$ can be applied to the same count data.

The [plus density](model.md#what-the-detector-records) for the first click is $`f_+`$. Conditioning on that click gives

```math
G(t,z)=e^{-kt}
   +z\int_0^t f_+(u)G(t-u,z)\,du.
```

Let $`s`$ be the Laplace variable and set $`x=s+k`$. Define

```math
\begin{aligned}
V&=(x+\delta)^2+w^2,\qquad D=xV,\\
U&=\tfrac{k}{2}\big[V+x(x+\delta)\big].
\end{aligned}
```

Since $`\widehat f_+(s)=U/D`$, the transformed survival is

```math
\widehat G(s,z)=\frac{V}{D-zU}.
```

For $`w>0`$, the polynomials $`D,U`$ are coprime. At $`x=0`$, $`U`$ is positive. At either zero of $`V`$, the product $`x(x+\delta)`$ is nonzero. Hence no root cancels at positive $`z`$. For $`w=0`$ and $`\delta>0`$, first divide all three polynomials by $`x+\delta`$. This leaves coprime $`D=x(x+\delta)`$ and $`U=k(2x+\delta)/2`$, and numerator $`V=x+\delta`$. The all-plus case is already settled.

**Which decay is visible?** At $`z=0`$ the denominator has a simple real root $`-k`$. For small positive $`z`$ its continuation $`\lambda(z)`$ has derivative $`k/2`$ at zero, by implicit differentiation. For $`w>0`$ the pair starting at $`-k-\delta\pm iw`$ has derivative $`k/4`$ at zero. This follows from $`U/D'`$ at each root, with the derivative in $`s`$. Thus even for zero dephasing the real pole moves strictly ahead of the pair. In the quadratic case the other real root starts strictly below it. All these roots stay simple for sufficiently small $`z>0`$.

The leading residue tends to one as $`z`$ tends to zero. The clock samples therefore preserve the following real decay rate.

```math
\lim_{j\to\infty}
\frac{\log G(j\Delta,z)}{j\Delta}=\lambda(z).
```

## How one real pole forces the other roots

Use row convention for the competing Markov source. Let $`R_\pm`$ be nonnegative matrices of marked rates including the destination state. A mark may leave the state unchanged. Their row sums are $`r_\pm`$ and $`Q+R_++R_-`$ is conservative, with $`Q`$ the silent subgenerator. The survival probability for the same test is

```math
G_{\rm cl}(t,z)=\alpha e^{H_z t}\mathbf1,
\qquad H_z=Q+zR_+.
```

The term $`zR_+`$ restores only the transitions that pass. No renewal assumption enters this expression. All settings share the initial row and the three rate matrices.

For positive $`z`$, restrict the matrices for the survival calculation to states reachable from $`\alpha`$ by silent or plus transitions. This set is independent of $`z`$. On it, the largest real part of the spectrum of $`H_z`$ is a real eigenvalue and equals the grid decay rate. Indeed, a reachable block with this Perron eigenvalue contributes at least a positive multiple of its exponential after some fixed time, by retaining paths in that block and using a positive Perron vector. The matrix exponential is bounded above by that exponential times a polynomial. This also works with reducible dynamics. Consequently equality on the grid forces the eigenvalue $`\lambda(z)`$ for every sufficiently small positive $`z`$.

Write $`B(s,z)=\det(sI-H_z)`$ on this restriction. The observed branch satisfies $`z=D(s)/U(s)`$ at $`s=\lambda(z)`$. Substituting into $`B`$ gives a rational function of $`s`$ that vanishes at infinitely many distinct points, since $`\lambda'(0)>0`$. It vanishes identically. Equivalently,

```math
D-zU\quad\text{divides}\quad B(s,z).
```

Indeed, division as a polynomial in $`z`$ over rational functions of $`s`$ leaves zero remainder. Coprimality of $`D,U`$ makes the divisor primitive, so Gauss's lemma gives divisibility over polynomials. The argument forces one factor and allows arbitrary extra hidden modes.

At $`z=0`$ the characteristic polynomial therefore contains $`D`$. This already requires two states in the quadratic case. In the cubic case $`Q`$ has the **physical** pair $`-k-\delta\pm iw`$. The spectral bound of the restricted $`Q`$ is $`-k`$ by continuity from positive $`z`$. This limit controls even blocks that can be entered only via a plus click, which could have been missed by examining silence from preparation alone.

For a block of size $`m`$ carrying the pair, $`m\ge3`$ and its Perron eigenvalue $`b`$ is at most $`-k`$. The [shifted generator sector](exact-state-count.md#lower-bound-from-the-observed-modes) gives, for a total of $`n`$ states,

```math
w\le(b+k+\delta)\cot(\pi/m)
  \le\delta\cot(\pi/n).
```

This proves the lower bound, including impossibility at zero dephasing. A cubic denominator can therefore require arbitrarily many classical states. The long-time rate on the grid supplies one real decay at each setting. Varying the setting forces those decays to belong to the same polynomial.

## A check using one click

In the full-period example, conditional on exactly one click through time $`T=2`$, its time is uniform. The probability of one plus and no minus is

```math
\frac{k e^{-kT}}2
\left[T+\int_0^T e^{-\delta u}\cos(\omega u)\,du\right].
```

This gives **0.18681217**. The two-state model that matches the elapsed gaps instead gives **0.19463671**. Its conditional sign mean at time $`u`$ is $`e^{-\delta u}/(1+\pi^2)`$. Both models assign **0.33594750** to a plus sign on the first click with its gap in bin zero. Conditioning on the window containing just one click brings in the no-click probability for the rest of the window and changes the integral. This comparison refutes that particular shortcut. The sector argument excludes *every* undersized model.

[Finite count tests and certified margins](clock-tests.md) · [Numerical checks](../verification/README.md) · [Counting literature](../references/RELATED_WORK.md)
