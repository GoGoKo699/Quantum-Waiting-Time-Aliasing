#!/usr/bin/env python3
"""Check fixed-clock count statistics against the physical two-level dynamics."""

from math import atan2, ceil, cos, exp, pi, sin, sqrt, tan

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm


TOL = 1e-11
K, DELTA, OMEGA, WIDTH = 0.5, 0.5, pi, 2.0


def close(actual, reference):
    np.testing.assert_allclose(actual, reference, atol=TOL, rtol=0, equal_nan=False)


def solve(matrix, rhs):
    """Use a general solver, including for complex symmetric non-Hermitian matrices."""
    solution = np.linalg.solve(matrix, rhs)
    close(matrix @ solution, rhs)
    return solution


def quantum(k, delta, omega):
    """Return column-vectorized superoperators directly from H and the jumps."""
    e = np.eye(2)
    z = np.diag([1.0, -1.0])
    plus = np.array([1.0, 1.0]) / sqrt(2)
    minus = z @ plus
    prep = np.outer(plus, plus)
    h = (omega / 2) * z
    q = -1j * (np.kron(e, h) - np.kron(h.T, e))
    q += delta / 2 * (np.kron(z, z) - np.eye(4))
    marks = []
    for ket in [plus, minus]:
        jump = sqrt(k) * np.outer(plus, ket)
        effect = jump.T @ jump
        q -= (np.kron(e, effect) + np.kron(effect.T, e)) / 2
        marks.append(np.kron(jump.conj(), jump))
    return q, *marks, prep.flatten(order="F"), e.flatten(order="F")


def cycle(k, delta, omega, n, amplitude=1.0):
    """Build an unbinned cycle (or a zero-frequency switch), column convention."""
    if n == 1:
        g = np.zeros((1, 1))
    elif n == 2:
        g = delta / 2 * np.array([[-1, 1], [1, -1]])
    else:
        angle = 2 * pi / n
        total = delta / (1 - cos(angle))
        diff = omega / sin(angle)
        a, b = (total + diff) / 2, (total - diff) / 2
        if min(a, b) < 0:
            raise ValueError("Negative cycle rate.")
        forward = np.roll(np.eye(n), 1, axis=0)
        g = a * forward + b * forward.T - total * np.eye(n)
    prep = np.eye(n)[0]
    contrast = amplitude * np.cos(2 * pi * np.arange(n) / n)
    rplus = np.outer(prep, k * (1 + contrast) / 2)
    rminus = np.outer(prep, k * (1 - contrast) / 2)
    return g - k * np.eye(n), rplus, rminus, prep, np.ones(n)


def prefixes(model, settings):
    """Product of possibly different counting weights in successive windows."""
    q, plus, minus, state, trace = model
    values = []
    for duration, zp, zm in settings:
        state = expm(duration * (q + zp * plus + zm * minus)) @ state
        values.append(trace @ state)
    return np.array(values)


def one_plus(model, t):
    """Exactly one click, marked plus, with no others through t."""
    q, plus, _, state, trace = model
    # Two layers, either no click or exactly one plus so far.
    gen = np.block([[q, np.zeros_like(q)], [plus, q]])
    return trace @ expm(t * gen)[len(q):, :len(q)] @ state


def elapsed_plus(model, t):
    """First click arrives by t and is plus. Later clicks are unrestricted."""
    q, plus, _, state, trace = model
    return trace @ plus @ solve(q, (expm(t * q) - np.eye(len(q))) @ state)


def transformed(k, delta, omega, s, z):
    x = s + k
    v = (x + delta) ** 2 + omega**2
    return v / (x * v - z * k * (v + x * (x + delta)) / 2)


def check_timing_conventions():
    """Compare the same two readings without using their spectral proof."""
    qubit = quantum(K, DELTA, OMEGA)
    unbinned = cycle(K, DELTA, OMEGA, 20)
    # The exact full-period elapsed-gap construction, used on its own terms.
    alias = cycle(K, DELTA, 0, 2, amplitude=1 / (1 + pi**2))
    integral = quad(lambda u: exp(-DELTA*u) * cos(OMEGA*u), 0, WIDTH)[0]
    # Given one Poisson click, its time is uniform over the window.
    physical = K * exp(-K * WIDTH) * (WIDTH + integral) / 2
    first = quad(
        lambda t: K * exp(-K*t) * (1 + exp(-DELTA*t)*cos(OMEGA*t)) / 2,
        0, WIDTH,
    )[0]
    for model in (qubit, unbinned, alias):
        close(elapsed_plus(model, WIDTH), first)
    for model in (qubit, unbinned):
        close(one_plus(model, WIDTH), physical)
    alias_mass = one_plus(alias, WIDTH)
    if alias_mass - physical <= 0.005:
        raise AssertionError("The full-period example must distinguish the two models.")
    settings = [(WIDTH, 0.01, 0)]
    if (prefixes(alias, settings) - prefixes(qubit, settings)).real[0] <= 1e-6:
        raise AssertionError("The pass probabilities should differ.")
    print(f"First click by T, marked plus (all three models): {first:.12f}")
    print(f"Exactly one click, plus: qubit {physical:.12f}, elapsed model {alias_mass:.12f}")


def check_processes():
    """Cross-check cumulatively weighted counts and the renewal resolvent."""
    cases = [
        (K, DELTA, OMEGA, 20),
        (0.6, 0.9, -1.2, 5),
        (1.0, 0.4, 0.0, 2),
        (0.7, 0.0, 0.0, 1),
        (K, 0.0, OMEGA, None),
    ]
    for k, delta, omega, n in cases:
        model = quantum(k, delta, omega)
        q, plus, _, state, trace = model
        for s in [0.18, 1.0, 5.1]:
            for z in [0.0, 0.003, 0.23, 0.97]:
                value = trace @ solve(s * np.eye(len(q)) - q - z * plus, state)
                close(value, transformed(k, delta, omega, s, z))
        for width in [0.3, 1, 2, 4.7]:
            # Unmarked counts must have the Poisson generating function.
            close(prefixes(model, [(width, 0.6, 0.6)]), [exp(-0.4 * k * width)])
            if n is None:
                continue
            classic = cycle(k, delta, omega, n)
            marks = [(0.3, 0.8), (0.76, 0.0), (0.0, 0.82), (1.0, 1.0)]
            settings = [(width, a, b) for a, b in marks]
            close(prefixes(model, settings), prefixes(classic, settings))
    print("Passed five physical settings, including zero dephasing and zero frequency.")


def check_finite_grid():
    """Check 58 weights and 21 horizons in the 19-state exclusion example."""
    n = 19
    if ceil(pi / atan2(DELTA, OMEGA)) != n + 1:
        raise AssertionError("Unexpected example size.")
    margins = []
    errors = []
    for model_index, model in enumerate([quantum(K, DELTA, OMEGA), cycle(K, DELTA, OMEGA, 20)]):
        q, plus, _, initial, trace = model
        for j in range(1, 3*n + 2):
            z = j / 5800
            r = K*z / 2
            v0 = DELTA**2 + OMEGA**2
            coeff = [1, 2*DELTA - 2*r, v0 - 3*r*DELTA, -r*v0]
            roots = np.roots(coeff)
            u = max(roots, key=lambda x: x.real)
            c = max(roots, key=lambda x: x.imag)
            if not (r < u.real < 2*r and abs(u.imag) < TOL and c.imag > 0):
                raise AssertionError("Root structure disagrees with the sign test.")
            if not model_index:
                margins.append(c.imag - (u.real - c.real) / tan(pi/n))
            residues = ((roots+DELTA)**2 + OMEGA**2)/np.polyval(np.polyder(coeff), roots)
            step = expm(WIDTH * (q + z*plus))
            state = initial
            for horizon in range(1, n+3):
                state = step @ state
                predicted = residues @ np.exp((roots-K) * WIDTH * horizon)
                errors.append(abs(trace @ state - predicted))
    if min(margins) <= 0.08 or not np.isfinite(errors).all() or max(errors) > TOL:
        raise AssertionError("Check frequency sector and clock-grid probabilities.")
    print(f"Minimum sector excess (frequency units): {min(margins):.12f}")
    print(f"Maximum probability discrepancy on the finite table: {max(errors):.3g}")


def check_erlang():
    """Probe the uniform timing approximation for a nonrenewal marked chain."""
    # Here the chain uses row convention, as in the finite test proof.
    rp = np.array([[1., 2., 0.], [3., 2., 0.], [0., 0., 0.]])
    rm = np.diag([1., 0., 0.])
    alpha = np.array([0.7, 0.3, 0.])
    size = 3
    stages = 4096
    for scale in [0.001, 1.0, 100.0]:
        silent = np.array([[0., 0., 1.], [0.4, 0., 0.], [0., 0., 0.]])
        q = silent - np.diag((silent+rp+rm).sum(axis=1))
        for z in [0.001, 0.78]:
            h = scale*(q + z*rp)
            for t in [0.05, 1.0, 30.0]:
                transition = expm(t*h)
                exact = (alpha @ transition).sum()
                density = alpha @ transition @ (-h.sum(axis=1))
                inv = solve(np.eye(size)-t*h/stages, np.eye(size))
                approx = (alpha @ np.linalg.matrix_power(inv, stages)).sum()
                if not (0 <= t*density <= size and
                        abs(approx-exact) <= 2*size/sqrt(stages) + 4/stages):
                    raise AssertionError("Uniform Erlangization bound failed.")
    print("Passed timing checks including a silent trap and state-dependent marks.")


if __name__ == "__main__":
    check_timing_conventions()
    check_processes()
    check_finite_grid()
    check_erlang()
