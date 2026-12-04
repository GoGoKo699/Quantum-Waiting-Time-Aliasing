# Full-period fluorescence gaps

[Overview](../README.md) · [Marked state count](exact-state-count.md) · [Phase-type bridge](../learning/PHASE_TYPE_BRIDGE.md) · [Quantum Fluorescence Markov Cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost)

The marked qubit has exponential unmarked survival. Its oscillation is visible in the difference of the two marked bin masses, and a suitable choice of mark probabilities corrects the effect of aliasing. For a resonantly driven emitter with independent photon loss and no dark counts, the unmarked gaps carry the signal. Each detected click resets the emitter. The recorder bins each completed elapsed gap, and the probability of bin $`j`$ is the difference of survival probabilities at $`j\Delta`$ and $`(j+1)\Delta`$. The state lower bound uses this marginal and allows hidden state to persist across clicks. [Marked model](model.md) · [Fluorescence proof](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/main/science/full-period-bins.md)

Write the fluorescence waiting poles as $`-A`$ and $`-C\pm ib`$, with $`g=C-A`$ and $`b>0`$. If the bin width spans $`m`$ complete oscillation periods, $`b\Delta=2\pi m`$, the samples agree with a real interpolation of the form

```math
S_{\mathrm{R}}(t)=Ue^{-At}-Ve^{-Ct},\qquad U-V=1,\quad V>0.
```

For $`g>0`$ both decay modes are observed. A two-stage Coxian realizes this interpolation when its density at zero is nonnegative, equivalently $`b^2\ge Cg`$. When the density is negative, a valid model can add a damped sine to the survival. A term at angular frequency $`\pi/\Delta=b/(2m)`$ vanishes at every sample because $`\sin(\pi j)=0`$. Its derivative can change the sign of the density at zero. One exponential stage followed by a three-state cycle realizes the corrected survival in the four-state regime. The three-state branch uses a conjugate pair whose frequency $`b/m`$ aliases onto the faster observed decay. [Constructions and lower bounds](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/main/science/full-period-bins.md)

| Full-period parameters | Exact minimum |
| --- | ---: |
| $`g=0`$ | 1 |
| $`g>0`$ and $`b^2\ge Cg`$ | 2 |
| $`b^2 \lt Cg`$ and $`b/m\le g/\sqrt{3}`$ | 3 |
| $`b^2 \lt Cg`$ and $`b/m>g/\sqrt{3}`$ | 4 |

At $`\gamma/2=1`$, the one-period examples have $`A=1/2`$ and $`C=5/4`$.

| $`\Omega^2`$ | Efficiency $`\eta`$ | Bin width $`\Delta`$ | Real-interpolation density at zero | Exact minimum |
| ---: | ---: | ---: | ---: | ---: |
| $`5/4`$ | $`4/5`$ | $`8\pi/\sqrt{7}`$ | $`-1/4`$ | 4 |
| $`2`$ | $`11/16`$ | $`8\pi/\sqrt{19}`$ | $`1/14`$ | 2 |

Here $`\Omega`$ denotes the emitter's Rabi frequency. The shared verifier constructs autonomous generators for both examples and checks their sampled survival. [Fluorescence verifier](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/main/verification/verify_full_period.py)
