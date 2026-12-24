# The qubit record and the classical model

[Overview](../README.md) · [Elapsed gaps](exact-state-count.md) · [Clock counts](clock-windows.md) · [Related work](../references/RELATED_WORK.md)

## What the detector records

After preparing the X eigenstate $`|+\rangle`$, a qubit precesses under a fixed Hamiltonian and dephases along Z. Two monitored jumps record a sign and return the qubit to the same state. With $`\hbar=1`$, the Hamiltonian, monitored jumps and unobserved dephasing operator are

```math
\begin{aligned}
H&=\frac{\omega Z}{2},\\
L_\pm&=\sqrt{k}\,|+\rangle\langle\pm|,\\
L_z&=\sqrt{\delta/2}\,Z,
\end{aligned}
```

where $`k>0`$, $`\delta\ge0`$ and $`\omega\in\mathbb R`$. Each monitored jump has the form of an X-basis measurement followed by preparation of $`|+\rangle`$. Since the monitored effects sum to $`kI`$, the instantaneous total click rate is state independent. Conditioning on no monitored click contributes the scalar survival factor $`e^{-kt}`$. The normalized no-click state evolves under the Hamiltonian and the unobserved dephasing alone. Its X expectation is $`e^{-\delta t}\cos(\omega t)`$.

For one nonnegative waiting time $`T`$ and its sign $`S`$, the joint density is therefore

```math
f_\pm(t)=\frac{k e^{-kt}}{2}\bigl[1\pm e^{-\delta t}\cos(\omega t)\bigr].
```

The successive waiting-time and sign pairs are independent and identically distributed. The unsigned point process is Poisson with rate k. The dependence of the sign on the preceding gap retains the precession signal.

Fix a bin width $`\Delta>0`$. In the elapsed-gap experiment the output is the sequence of pairs $`(J,S)`$ with $`J=\lfloor T/\Delta\rfloor`$. The recorder measures each elapsed gap before rounding it down. Differencing independently rounded absolute timestamps describes a different record. The detector's binning is passive, and the simulator has no access to its elapsed-time reading.

Let $`p_j^\pm=\Pr(J=j,S=\pm)`$, $`s_j=p_j^+-p_j^-`$, and define

```math
\begin{aligned}
A&=k+\delta,\qquad \mu=e^{-k\Delta},\\
\nu&=e^{(-A+i\omega)\Delta},\\
I_\omega&=\frac{1-\nu}{A-i\omega}.
\end{aligned}
```

Integrating the density over a bin gives

```math
p_j^++p_j^-=(1-\mu)\mu^j,\qquad
s_j=k\,\mathrm{Re}(I_\omega\nu^j).
```

In this elapsed-gap model the alias frequency is $`\Omega=\mathrm{dist}(\omega,(2\pi/\Delta)\mathbb Z)`$. Choose a signed principal alias $`\widetilde\omega`$ congruent to $`\omega`$ modulo $`2\pi/\Delta`$, with $`|\widetilde\omega|=\Omega`$. Either sign at a Nyquist alias gives the same conclusions. The attenuation and phase in $`I_\omega`$ depend on the original continuous frequency, including its winding within a bin.

## Autonomous classical simulator

The classical source is a time-homogeneous continuous-time Markov model with n persistent states. Between recorded clicks its unobserved transitions have constant nonnegative rates. Each recorded mark also has a constant, possibly state-dependent rate, and may change the hidden state. Arrival rates and destination probabilities can vary across states and marks. Recorded clicks may leave the hidden state unchanged. A separate timing device, time-dependent controls, and access to the recorder's clock are outside this model. All finite internal timing stages count toward n. Rates can be arbitrary finite numbers unless explicitly bounded. We take the observable record from an identified initialization boundary or immediately after an observed click.

Use row convention. Write Q for the killed generator governing the states before the next record and $`\alpha`$ for the initial row distribution. Off-diagonal entries satisfy $`Q_{ab}\ge0`$. The row sums satisfy $`Q\mathbf1=-(r_++r_-)`$, with $`r_\pm`$ the nonnegative columns of signed click rates. The survival probability and bin law are

```math
\begin{aligned}
{\cal S}(t)&=\alpha e^{Qt}\mathbf1,\\
q_j^\pm&=\alpha P^j v_\pm,\qquad P=e^{Q\Delta},\\
v_\pm&=\int_0^\Delta e^{Qt} r_\pm\,dt.
\end{aligned}
```

The lower bound for elapsed gaps uses only one interval. Any model that reproduces the complete record reproduces its first-interval marginal, even if its internal states retain information about earlier clicks. The constructive simulator resets to a fixed state after every click, so matching its one-interval law also matches the full sequence. The statistical tests sample successive completed intervals. Their confidence bounds cover correlated models with almost surely finite intervals at the sampled observation boundaries.

## A laboratory clock that keeps running

The second detector groups clicks in consecutive windows of width $`\Delta`$ from preparation. It stores each sign's multiplicity, discarding order and times within the window. Every click resets the qubit as usual. The window boundary never resets the source. To follow a classical source through many clicks, specify the nonnegative rate matrices $`R_\pm`$ whose entries record both the emitting and destination states. Then $`R_\pm\mathbf1=r_\pm`$. All trials share the same model and initial row. The recorder acts passively, with no intervention in either source.

The [clock theorem](clock-windows.md) uses cumulative counts from preparation to each boundary. It proves that the physical frequency controls the exact state cost at every width. The [finite clock test](clock-tests.md) uses repeated preparations. Error bounds for imperfect elapsed gaps in [the first experiment](finite-data.md) require their own detector assumptions.
