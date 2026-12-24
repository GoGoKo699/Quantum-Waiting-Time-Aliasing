# Reproduce both detector rules

From the repository root, install the numerical dependencies and run the fixed checks.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py --self-test
python verification/verify_clock.py
```

## Counts in fixed clock windows

[The clock checks](verify_clock.py) construct the two-level density-matrix generator from the Hamiltonian and jump operators. They compare its signed counts with the full-frequency cycle, including joint generating functions that weight successive windows differently. Direct resolvent solves check the rational survival transform against the physical generator in five settings, including zero frequency and zero dephasing. All probability and resolvent comparisons use absolute tolerance $`10^{-11}`$ for these small double-precision examples.

For $`k=\delta=1/2`$, $`\omega=\pi`$ and window width 2, the Poisson probability of exactly one click and its uniform conditional time predict the second row independently of the matrix calculation.

| Observable | Qubit | Full 20-state cycle | Elapsed-gap 2-state model |
| --- | ---: | ---: | ---: |
| First click arrives by time 2 and is plus | 0.33594750 | 0.33594750 | 0.33594750 |
| Exactly one click by time 2, and it is plus | 0.18681217 | 0.18681217 | 0.19463671 |

The clock script also compares all 58 weights and 21 horizons of the [19-state exclusion example](../science/clock-tests.md#choosing-the-settings) using residues, quantum propagation and classical propagation. The smallest sector excess is about 0.13776 in frequency units. The last test checks the Erlang time approximation on a three-state network with a silent trap. These are numerical cross-checks. The [general proof](../science/clock-tests.md) establishes a positive probability margin. The script does not run quantifier elimination or estimate the sample size of that test.

## Rounded elapsed gaps

[The elapsed-gap suite](verify.py) compares the analytic bin integrals against an augmented matrix exponential of the qubit's Bloch equations. For finite ideal state counts it also constructs the classical generator, integrates both click channels by a separate matrix exponential, and compares fifty successive bins. Other cases exercise the discrete-time control, sector boundaries, symmetric outcome flips, independent lost clicks, and a fixed timing offset within the bounded-error model.

Run the half-period example and then double the bin width for the same physical source.

```sh
python verification/verify.py
python verification/verify.py --width 2
```

The ideal continuous-time state thresholds are 20 and 2, respectively. At half-period resolution the guaranteed two-state separation from the first three signed bins is approximately 0.00852 in the largest absolute bin discrepancy. The script also compares the same half-period record to a two-state discrete-time bin clock.

For an imperfect readout, the next command independently keeps 80% of clicks and flips 10% of recorded signs. It reports expected bin masses before timing error and subtracts the worst-case bin-boundary mass for the specified elapsed-time error. Times are clipped at zero after applying the error.

```sh
python verification/verify.py --retention 0.8 --flip 0.1 --jitter-bound 0.001
```

The reported state threshold always refers to the ideal source and passive binning. The sign margin applies to the selected observation model. A zero margin means the three-bin sign test does not certify an exclusion. The exact converse for arbitrary hidden transition rates is in the scientific proof. This script uses double precision, flags sector boundaries rounded to equality, and caps the dense numerical comparison independently of the theorem.
