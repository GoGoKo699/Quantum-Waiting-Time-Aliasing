# The exact autonomous state count

[Overview](../README.md) · [Model](model.md) · [Finite data](finite-data.md) · [Related work](../references/RELATED_WORK.md)

## Statement

For the ideal qubit record in the [model](model.md), the smallest number of autonomous classical states that match the entire binned output law is

```math
n_*=
\begin{cases}
\max\{3,\lceil\pi/\arctan(\delta/\Omega)\rceil\},
   & \Omega>0,\ \delta>0,\\
\infty, & \Omega>0,\ \delta=0,\\
2, & \Omega=0,\ \delta>0,\\
1, & \Omega=0,\ \delta=0.
\end{cases}
```

Here $`\Omega=\mathrm{dist}(\omega,(2\pi/\Delta)\mathbb Z)`$. With positive $`\delta`$ and $`\Omega`$, the lower bound is equivalent to $`\Omega\le\delta\cot(\pi/n)`$ and $`n\ge3`$. State count is an exact reproduction criterion. Approximate tests with finite data are treated [separately](finite-data.md).

## Lower bound from the observed modes

Use the row convention of the [classical model](model.md). Suppose a finite hidden model matches the first interval. Remove any state unreachable from $`\alpha`$ along no-record paths. Every diagonal irreducible block B of the remaining killed generator Q has Perron spectral bound $`s(B)\le-k`$. Indeed, there is positive mass in that block at some bin boundary before a click. Restrict subsequent paths to B. If $`v>0`$ is the Perron right eigenvector of B, then $`\mathbf1\ge c v`$ for some $`c>0`$, so the survival within B starting at any of its states is bounded below by a positive constant times $`e^{s(B)t}`$. The exact sampled survival $`\alpha e^{Qj\Delta}\mathbf1=e^{-kj\Delta}`$ disallows $`s(B)>-k`$. This argument uses positivity and permits both reducible generators and state-dependent click rates.

The signed bin generating function of a classical model is $`\alpha(I-zP)^{-1}(v_+-v_-)`$ with $`P=e^{Q\Delta}`$. A pole at $`z=1/\nu`$ forces $`\nu`$ to be an eigenvalue of P. For the target, the signed sequence is $`k\mathrm{Re}(I_\omega\nu^j)`$, where $`I_\omega=(1-\nu)/(k+\delta-i\omega)`$. For nonreal $`\nu`$, both conjugate modes are present since $`I_\omega\ne0`$. At a real sampled mode, $`\mathrm{Re}(I_\omega)>0`$ since $`1-\nu>0`$ and $`k+\delta>0`$. This includes the Nyquist case $`\nu<0`$, where the two conjugate modes merge into one negative mode and retain a positive real coefficient.

By spectral mapping, some reachable block B of Q has an eigenvalue

```math
\lambda=-k-\delta+i\omega',\qquad
\omega'=\omega+\frac{2\pi\ell}{\Delta},\quad \ell\in\mathbb Z.
```

For $`\Omega>0`$, the eigenvalue is nonreal, even when its sampled image is negative real. Let m be the size of B and $`D=\mathrm{diag}(v)`$ with $`v`$ the positive Perron vector of this block. Then $`G=D^{-1}(B-s(B)I)D`$ has nonnegative off-diagonal entries and row sums zero. A one- or two-state real generator has only real eigenvalues. For $`m\ge3`$, Runnenberg's generator sector bounds the imaginary part of the shifted eigenvalue by $`(s(B)-\mathrm{Re}\lambda)\cot(\pi/m)`$. The combination with survival gives [Davies, Theorem 9](https://doi.org/10.1214/EJP.v15-733).

```math
\Omega \le |\omega'|
\le (s(B)+k+\delta)\cot(\pi/m)
\le \delta\cot(\pi/n).
```

This excludes finite n at zero dephasing for a nonzero alias. With $`\Omega=0`$ and $`\delta>0`$, the marked output includes distinct real modes $`\mu=e^{-k\Delta}`$ and $`\nu=e^{-(k+\delta)\Delta}`$. A one-state process has a single decay and a constant conditional mark law across bins, so two states are necessary. At $`\Omega=\delta=0`$ the two modes coincide, and a single state suffices.

## A cycle attains the bound

For $`\Omega>0`$ and $`\delta>0`$, put $`n=n_*`$ and $`\theta=2\pi/n`$. The classical internal state is a site j on a cyclic ring. It jumps one site forward at rate a and backward at rate b, where

```math
a+b=\frac{\delta}{1-\cos\theta},\qquad
a-b=\frac{\widetilde\omega}{\sin\theta}.
```

The sector inequality gives $`a,b\ge0`$. The complex function $`u(j)=e^{i\theta j}`$ evolves under the generator with eigenvalue $`-\delta+i\widetilde\omega`$. The process starts at site zero. At a rate-k click, it emits a sign of mean $`\mathrm{Re}[c\,u(j)]`$ at its then-current site, then resets to site zero. Use

```math
c=\frac{k+\delta-i\widetilde\omega}{k+\delta-i\omega}.
```

This is a valid sign rule since $`|c|\le1`$. Its signed bin mass equals

```math
k\,\mathrm{Re}\!\left[
c \frac{1-e^{(-A+i\widetilde\omega)\Delta}}{A-i\widetilde\omega}
e^{(-A+i\widetilde\omega)j\Delta}\right]
= k\mathrm{Re}(I_\omega\nu^j).
```

An alias preserves the sampled oscillation, while c compensates for the change in integration within each bin. The total waiting distribution is exponential with rate k, so the two signed probabilities are fixed by their sum and difference. The reset makes the entire output record a sequence of independent pairs with this law.

For $`\Omega=0`$ and $`\delta>0`$, use two states with symmetric switching rate $`\delta/2`$, eigenfunction $`(1,-1)`$ and the same mark rule with $`\widetilde\omega=0`$. For $`\Omega=\delta=0`$, use one state with constant sign mean $`\mathrm{Re}(c)`$. The proof also applies to unbinned gaps by comparing their Laplace transforms and matching the actual frequency without a mark correction. In that case the state threshold uses $`|\omega|`$ in place of $`\Omega`$.

## The same binned law with a discrete update

Let the sampled phase be $`e^{i\omega\Delta}=e^{2\pi i\ell/m}`$ with integers $`\ell,m`$ relatively prime and $`m\ge2`$. A discrete source that advances on the bin grid uses m states. At each step it exits with probability $`1-\mu`$. Conditional on continuation, it rotates by $`\ell`$ modulo m with probability $`e^{-\delta\Delta}`$ and jumps to a uniformly drawn site otherwise. With $`u(j)=e^{2\pi i j/m}`$, the one-step continuation kernel sends u to $`e^{-\delta\Delta+i\omega\Delta}u`$. At exit its sign mean is $`\mathrm{Re}(C u)`$, where $`C=k I_\omega/(1-\mu)`$. Since

```math
|C|\le \frac{\int_0^\Delta k e^{-kt}\,dt}{1-\mu}=1,
```

the marks are admissible. Starting from site zero and resetting on exit gives the desired law. This model is supplied a discrete bin update. It demonstrates the constraint that continuous-time autonomy places on the same observed data. In particular, at the Nyquist phase the discrete model uses two states for every dephasing rate. The resolved continuous-time count diverges as $`\delta\downarrow0`$.

For the explicit example, take $`k=\delta=1/2`$ and $`\omega=\pi`$ in fixed time units. At $`\Delta=1`$ the Nyquist mode gives $`n_*=20`$. At $`\Delta=2`$ one bin spans a full precession period and $`\Omega=0`$, so $`n_*=2`$. An explicit [three-bin test](finite-data.md#three-bins-exclude-two-autonomous-states) at $`\Delta=1`$ tolerates a signed-bin error of about $`0.00852`$ per coordinate.

## Holding rates in a classical realization

Define $`\Lambda=\max_i(-Q_{ii})`$. For any exact realization with $`\Omega,\delta>0`$, one also has

```math
\Lambda\ge k+\frac{\delta^2+\Omega^2}{2\delta}.
```

To see this, use the block and conservative generator G from the lower bound. Its exit rates are at most $`\Lambda+s(B)`$. Write $`\epsilon=s(B)+k+\delta`$, with $`0<\epsilon\le\delta`$. The stochastic matrix $`I+G/(\Lambda+s(B))`$ has eigenvalue $`1+(-\epsilon+i\omega')/(\Lambda+s(B))`$. The unit-disk eigenvalue bound implies $`\Lambda+s(B)\ge(\epsilon^2+\omega'^2)/(2\epsilon)`$. Substituting for $`s(B)`$ and increasing $`\epsilon`$ to $`\delta`$ gives the stated bound. At $`\Omega=\delta\cot(\pi/n)`$, the attaining cycle has one zero directional rate and saturates this rate bound. This holding-rate comparison concerns the escape or click hazard in the simulator. It does not account for physical control or measurement complexity in a qubit implementation.
