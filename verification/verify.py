#!/usr/bin/env python3
"""Reproduce the marked waiting-time examples and check the model formulas."""

from argparse import ArgumentParser
from dataclasses import dataclass
import math

import numpy as np
from scipy.linalg import expm


TOLERANCE = 5e-12


@dataclass(frozen=True)
class Record:
    rate: float
    dephasing: float
    frequency: float
    width: float

    def __post_init__(self):
        parameters = (self.rate, self.dephasing, self.frequency, self.width)
        if not all(math.isfinite(value) for value in parameters):
            raise ValueError("Physical parameters must be finite.")
        if self.rate <= 0 or self.width <= 0 or self.dephasing < 0:
            raise ValueError("Require rate > 0, width > 0, and dephasing >= 0.")
        if not all(math.isfinite(value) for value in (self.tick, self.decay, self.phase)):
            raise ValueError("Parameters scaled by the bin width must be finite.")
        if self.tick == 0 or (self.dephasing > 0 and self.decay == 0):
            raise ValueError("A positive scaled rate underflows at this precision.")
        if self.frequency != 0 and self.phase == 0:
            raise ValueError("The scaled precession frequency underflows.")
        if not math.isfinite(self.tick + self.decay):
            raise ValueError("The sum of the scaled rates must be finite.")

    @property
    def tick(self):
        return self.rate * self.width

    @property
    def decay(self):
        return self.dephasing * self.width

    @property
    def phase(self):
        return self.frequency * self.width

    @property
    def alias(self):
        return math.remainder(self.phase, math.tau)


def state_threshold(record):
    """Return (states, near_integer_boundary), with None for infinite order."""
    if record.alias == 0:
        return (1 if record.decay == 0 else 2), False
    if record.decay == 0:
        return None, False

    sector_angle = math.atan2(record.decay, abs(record.alias))
    if sector_angle == 0 or not math.isfinite(math.pi / sector_angle):
        raise ValueError("The finite state threshold exceeds floating-point range.")
    order = math.pi / sector_angle
    nearest = round(order)
    boundary = abs(order - nearest) <= 16 * math.ulp(order)
    if order >= 2**49:
        raise ValueError("Floating-point precision cannot resolve this state threshold.")
    return max(3, nearest if boundary else math.ceil(order)), boundary


def _marked(total, contrast):
    """Put the plus and minus masses in separate columns."""
    return 0.5 * np.column_stack((total + contrast, total - contrast))


def _bin_mode(exponent, bins):
    """Integrate a dimensionless exponential across each bin."""
    return np.exp(exponent * bins) * (np.expm1(exponent) / exponent)


def _validate_detector(retention, flip):
    if not 0 < retention <= 1 or not 0 <= flip <= 1:
        raise ValueError("Require 0 < retention <= 1 and 0 <= flip <= 1.")


def analytic_bins(record, count, retention=1.0, flip=0.0):
    """Evaluate the renewal formula, including independent losses and mark flips."""
    _validate_detector(retention, flip)
    bins = np.arange(count)
    observed_rate = retention * record.tick
    hidden_rate = (1 - retention) * record.tick
    if observed_rate == 0:
        raise ValueError("The observed rate underflows at this precision.")

    total_mode = _bin_mode(-observed_rate, bins)
    separation = complex(record.decay + hidden_rate, -record.phase)
    if separation == 0:
        contrast = total_mode
    else:
        constant = hidden_rate / separation
        oscillation = complex(record.decay, -record.phase) / separation
        mode = _bin_mode(complex(-(record.tick + record.decay), record.phase), bins)
        contrast = np.real(constant * total_mode + oscillation * mode)
    return _marked(observed_rate * total_mode, (1 - 2 * flip) * observed_rate * contrast)


def bloch_bins(record, count, retention=1.0, flip=0.0):
    """Integrate the conditional qubit evolution via matrix exponentiation."""
    _validate_detector(retention, flip)
    observed_rate = retention * record.tick
    hidden_rate = (1 - retention) * record.tick
    damping = record.tick + record.decay

    # First three coordinates are the trace and the unnormalized X and Y
    # components. The last two collect observed plus and minus masses.
    evolution = np.zeros((5, 5))
    evolution[:3, :3] = [
        [-observed_rate, 0, 0],
        [hidden_rate, -damping, -record.phase],
        [0, record.phase, -damping],
    ]
    evolution[3:, :2] = (observed_rate / 2) * np.array(
        [[1, 1 - 2 * flip], [1, -(1 - 2 * flip)]]
    )
    step = expm(evolution)
    state = np.array([1.0, 1.0, 0.0])
    probabilities = np.empty((count, 2))
    for index in range(count):
        probabilities[index] = step[3:, :3] @ state
        state = step[:3, :3] @ state
    return probabilities


def _cycle(record, states):
    """Construct dimensionless internal rates and the click mark contrast."""
    correction = complex(record.tick + record.decay, -record.alias) / complex(
        record.tick + record.decay, -record.phase
    )
    if states == 1:
        return np.zeros((1, 1)), np.array([correction.real])
    if states == 2:
        generator = (record.decay / 2) * np.array([[-1, 1], [1, -1]])
        return generator, correction.real * np.array([1.0, -1.0])

    angle = math.tau / states
    total_rate = record.decay / (2 * math.sin(angle / 2) ** 2)
    difference = record.alias / math.sin(angle)
    clockwise = (total_rate + difference) / 2
    counterclockwise = (total_rate - difference) / 2
    if min(clockwise, counterclockwise) < -32 * math.ulp(total_rate):
        raise ArithmeticError("The proposed cycle has a negative rate.")
    identity = np.eye(states)
    shift = np.roll(identity, 1, axis=1)
    generator = max(0, clockwise) * (shift - identity)
    generator += max(0, counterclockwise) * (shift.T - identity)
    phase = angle * np.arange(states)
    return generator, np.real(correction * np.exp(1j * phase))


def ctmc_bins(record, count, states):
    """Integrate the explicit autonomous classical model without Fourier modes."""
    generator, contrast = _cycle(record, states)
    killed = generator - record.tick * np.eye(states)
    block = np.zeros((states + 2, states + 2))
    block[:states, :states] = killed
    block[:states, states:] = record.tick * _marked(np.ones(states), contrast)
    step = expm(block)
    survival = step[:states, :states]
    marks = step[:states, states:]
    state = np.eye(states)[0]
    probabilities = np.empty((count, 2))
    for index in range(count):
        probabilities[index] = state @ marks
        state = state @ survival
    return probabilities


def _discrete_shift(record, period):
    if period == 1 and record.decay > 0:
        raise ValueError("A decaying zero alias requires at least two discrete states.")
    turns = record.alias * period / math.tau
    shift_steps = round(turns)
    if abs(turns - shift_steps) > 16 * math.ulp(max(1, abs(turns))):
        raise ValueError("The sampled phase does not match the requested discrete period.")
    return shift_steps


def discrete_bins(record, count, period):
    """Use a discrete bin clock for an exactly commensurate sampled phase."""
    shift_steps = _discrete_shift(record, period)
    identity = np.eye(period)
    shift = np.roll(identity, shift_steps, axis=1)
    relaxation = math.exp(-record.decay)
    transition = relaxation * shift + (1 - relaxation) / period
    total_mass = -math.expm1(-record.tick)
    damping = complex(-(record.tick + record.decay), record.phase)
    contrast = (record.tick / total_mass) * (np.expm1(damping) / damping)
    state_contrast = np.real(contrast * np.exp(1j * math.tau * np.arange(period) / period))
    marks = _marked(np.full(period, total_mass), total_mass * state_contrast)
    state = identity[0]
    probabilities = np.empty((count, 2))
    survival = math.exp(-record.tick)
    for index in range(count):
        probabilities[index] = state @ marks
        state = survival * (state @ transition)
    return probabilities


def sign_margin(probabilities):
    """Return a lower bound from the two-state three-bin sign witness."""
    contrast = probabilities[:3, 0] - probabilities[:3, 1]
    signed = contrast * np.array([1, -1, 1])
    return max(0.0, float(min(signed))), contrast


def jitter_bounds(record, retention, errors, count):
    """Bound signed-bin shifts from bounded additive error, clipped at zero."""
    if not 0 <= errors < record.width / 2:
        raise ValueError("Require 0 <= jitter bound < half the bin width.")
    radius = errors / record.width
    rate = retention * record.tick
    boundaries = np.arange(1, count + 1)
    neighborhoods = np.exp(-rate * (boundaries - radius)) * (-np.expm1(-2 * rate * radius))
    return neighborhoods + np.concatenate(([0.0], neighborhoods[:-1]))


def discrepancy(actual, expected):
    if not np.all(np.isfinite(actual)) or not np.all(np.isfinite(expected)):
        raise ArithmeticError("Nonfinite probabilities in numerical comparison.")
    return float(np.max(np.abs(actual - expected)))


def check_run(label, actual, expected):
    error = discrepancy(actual, expected)
    if error > TOLERANCE:
        raise AssertionError(f"{label} mismatch {error:.3g} exceeds {TOLERANCE:.3g}.")
    if np.min(actual) < -TOLERANCE:
        raise AssertionError(f"{label} has negative probability.")
    return error


def self_test():
    fine = Record(0.5, 0.5, math.pi, 1)
    cases = [
        ("Nyquist", fine, 20, 2),
        ("full period", Record(0.5, 0.5, math.pi, 2), 2, 2),
        ("undamped full period", Record(0.5, 0, math.pi, 2), 1, 1),
        ("undamped Nyquist", Record(0.5, 0, math.pi, 1), None, 2),
        ("zero frequency", Record(0.9, 1.2, 0, 1), 2, 2),
        ("nonprincipal alias", Record(0.41, 0.82, 7.9, 1.4), 5, None),
        ("negative frequency", Record(1.7, 0.33, -5.2, 1), 11, None),
        ("three-cycle alias", Record(0.5, 0, 8 * math.pi / 3, 1), None, 3),
    ]
    edge_decay = math.tan(math.pi / 7)
    cases.extend(
        (label, Record(0.9, decay, 1, 1), states, None)
        for label, decay, states in [
            ("sector boundary", edge_decay, 7),
            ("below boundary", edge_decay * (1 - 1e-11), 8),
            ("above boundary", edge_decay * (1 + 1e-11), 7),
        ]
    )
    residuals = []
    for label, record, states, period in cases:
        assert state_threshold(record)[0] == states, label
        expected = analytic_bins(record, 50)
        residuals.append(check_run(label + " Bloch", bloch_bins(record, 50), expected))
        if states is not None:
            residuals.append(check_run(label + " CTMC", ctmc_bins(record, 50, states), expected))
        if period is not None:
            residuals.append(check_run(label + " discrete clock", discrete_bins(record, 50, period), expected))
    assert state_threshold(cases[-3][1])[1]
    assert not state_threshold(cases[-2][1])[1]
    assert not state_threshold(cases[-1][1])[1]

    imperfections = [
        (fine, 0.8, 0.1),
        (fine, 0.02, 0.5),
        (fine, 1.0, 1.0),
        (Record(0.6, 0, 0, 1), 0.3, 0.13),
        (Record(0.6, 0, 0, 1), 1.0, 0),
        (Record(0.6, 1e-12, -1e-12, 1), 0.999999999999, 0.17),
    ]
    for record, retention, flip in imperfections:
        expected = analytic_bins(record, 50, retention, flip)
        actual = bloch_bins(record, 50, retention, flip)
        residuals.append(check_run("imperfect Bloch", actual, expected))
        remaining_mass = math.exp(-50 * retention * record.tick)
        assert abs(float(np.sum(expected)) + remaining_mass - 1) < TOLERANCE

    exact_margin, _ = sign_margin(analytic_bins(fine, 3))
    assert abs(exact_margin - 0.008515597475934844) < 1e-14
    kept_margin, _ = sign_margin(analytic_bins(fine, 3, flip=0.1))
    assert abs(kept_margin - 0.8 * exact_margin) < 1e-14
    assert np.all(jitter_bounds(fine, 1, 0, 3) == 0)

    # Constant delay and zero clipping are a deterministic jitter example.
    # Integrate the ideal signed density over each preimage of the delayed bin.
    delay = 0.001
    exponent = complex(-(fine.tick + fine.decay), fine.phase)
    boundaries = np.maximum(0, np.arange(4) - delay)
    delayed = fine.tick * np.real(np.diff(np.exp(exponent * boundaries)) / exponent)
    _, ideal = sign_margin(analytic_bins(fine, 3))
    assert np.all(np.abs(delayed - ideal) <= jitter_bounds(fine, 1, delay, 3))
    print(f"Passed {len(cases)} ideal settings and {len(imperfections)} detector settings.")
    print(f"Largest marked-bin discrepancy across {len(residuals)} comparisons is {max(residuals):.3g}.")
    print(f"Nyquist three-bin margin is {exact_margin:.12g}.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rate", type=float, default=0.5, help="Original click rate (default 0.5).")
    parser.add_argument("--dephasing", type=float, default=0.5, help="Transverse decay rate (default 0.5).")
    parser.add_argument("--frequency", type=float, default=math.pi, help="Angular precession frequency (default pi).")
    parser.add_argument("--width", type=float, default=1, help="Elapsed-time bin width (default 1).")
    parser.add_argument("--bins", type=int, default=12, help="Number of verified bins (default 12).")
    parser.add_argument("--max-states", type=int, default=300, help="Maximum checked dense CTMC size (default 300).")
    parser.add_argument("--discrete-period", type=int, help="Compare a specified commensurate bin-clock model.")
    parser.add_argument("--retention", type=float, default=1, help="Independent probability of detecting each click.")
    parser.add_argument("--flip", type=float, default=0, help="Independent probability of reversing an observed mark.")
    parser.add_argument("--jitter-bound", type=float, default=0, help="Bound on absolute elapsed-time error.")
    parser.add_argument("--self-test", action="store_true", help="Run the fixed scientific verification suite.")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return

    try:
        if args.bins < 3 or args.max_states < 1:
            raise ValueError("Use at least three bins and a positive numerical state limit.")
        if args.discrete_period is not None and args.discrete_period < 1:
            raise ValueError("A discrete period must be positive.")
        record = Record(args.rate, args.dephasing, args.frequency, args.width)
        period = args.discrete_period
        if period is None and record.alias == 0:
            period = 1 if record.decay == 0 else 2
        if period is None and abs(record.alias) == math.pi:
            period = 2
        if period is not None:
            _discrete_shift(record, period)
        states, boundary = state_threshold(record)
        observed = analytic_bins(record, args.bins, args.retention, args.flip)
        qubit = bloch_bins(record, args.bins, args.retention, args.flip)
        residual = check_run("Bloch vs. integral", qubit, observed)
        bounds = jitter_bounds(record, args.retention, args.jitter_bound, 3)
        ideal = analytic_bins(record, args.bins)
        print(f"Ideal CTMC state threshold: {states if states is not None else 'no finite realization'}")
        if boundary:
            print("Sector boundary rounded to equality within double precision.")
        print(f"Observed-bin Bloch/integral discrepancy: {residual:.3g}")
        if states is not None and states <= args.max_states:
            residual = check_run("CTMC vs. integral", ctmc_bins(record, args.bins, states), ideal)
            print(f"Ideal CTMC/integral discrepancy: {residual:.3g}")
        elif states is not None:
            print("Dense CTMC comparison omitted at the configured numerical state limit.")
        if period is not None and period <= args.max_states:
            residual = check_run("Bin clock vs. integral", discrete_bins(record, args.bins, period), ideal)
            print(f"Ideal {period}-state discrete bin-clock discrepancy: {residual:.3g}")
        elif period is not None:
            print("Dense discrete clock comparison omitted at the configured numerical state limit.")
    except (ValueError, ArithmeticError) as error:
        parser.error(str(error))

    margin, contrast = sign_margin(observed)
    adjusted = max(0.0, float(min(contrast * np.array([1, -1, 1]) - bounds)))
    print("First three signed observed-bin masses:", ", ".join(f"{mass:.12g}" for mass in contrast))
    print(f"Two-state separation lower bound in these signed bins: {margin:.12g}")
    if args.jitter_bound > 0:
        print(f"Separation lower bound after bounded timing error: {adjusted:.12g}")


if __name__ == "__main__":
    main()
