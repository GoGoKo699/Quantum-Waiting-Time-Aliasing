# Reproduce the marked-bin comparisons

From the repository root, install the numerical dependencies and run the fixed checks.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py --self-test
```

The suite compares the analytic bin integrals against an augmented matrix exponential of the qubit's Bloch equations. For finite ideal state counts it also constructs the classical generator, integrates both click channels by a separate matrix exponential, and compares fifty successive bins. Other cases exercise the discrete-time control, sector boundaries, symmetric outcome flips, independent lost clicks, and a fixed timing offset within the bounded-error model.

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
