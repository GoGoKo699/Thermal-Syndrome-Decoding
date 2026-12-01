#!/usr/bin/env python3
"""Check the decoder witnesses with sparse matrices and exact Gibbs arithmetic."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import sqrt


CODE = (0, 3)
SYNDROME = (1, 2)
SYSTEM = range(4)
TOLERANCE = 2e-12


def close(actual, expected, description):
    if abs(actual - expected) > TOLERANCE:
        raise AssertionError(f"{description}: expected {expected}, got {actual}")


def check_matrix(actual, expected, description):
    for entry in actual.keys() | expected.keys():
        close(actual.get(entry, 0), expected.get(entry, 0), f"{description} at {entry}")


def channel(kraus, matrix):
    result = defaultdict(float)
    for operator in kraus:
        for (row, left), left_amplitude in operator.items():
            for (column, right), right_amplitude in operator.items():
                result[row, column] += (
                    left_amplitude * matrix.get((left, right), 0) * right_amplitude.conjugate()
                )
    return result


def check_trace_preserving(kraus, labels):
    gram = defaultdict(float)
    for operator in kraus:
        rows = defaultdict(list)
        for (target, source), amplitude in operator.items():
            rows[target].append((source, amplitude))
        for row in rows.values():
            for left, left_amplitude in row:
                for right, right_amplitude in row:
                    gram[left, right] += left_amplitude.conjugate() * right_amplitude
    check_matrix(gram, {(label, label): 1 for label in labels}, "column Gram matrix")


def gibbs_weights(levels, ratio):
    weights = {level: ratio ** level for level in levels}
    partition = sum(weights.values())
    return {level: weight / partition for level, weight in weights.items()}


def check_covariant_gibbs(kraus, ratio):
    check_trace_preserving(kraus, SYSTEM)
    weights = gibbs_weights(SYSTEM, ratio)
    gibbs = {(system, system): weight for system, weight in weights.items()}
    check_matrix(channel(kraus, gibbs), gibbs, "Gibbs fixed point")
    for left in SYSTEM:
        for right in SYSTEM:
            outputs = channel(kraus, {(left, right): 1})
            for (row, column), coefficient in outputs.items():
                if row - column != left - right:
                    close(coefficient, 0, "transfer between distinct Bohr modes")


def syndrome_matrix_unit(left, right, keep_code, dephase_syndrome=False):
    result = {(CODE[left], CODE[right]): keep_code}
    if not dephase_syndrome or left == right:
        result[SYNDROME[left], SYNDROME[right]] = 1 - keep_code
    return result


def choi_fidelity(decoder, noisy_matrix_unit):
    fidelity = 0
    for left in range(2):
        for right in range(2):
            repaired = channel(decoder, noisy_matrix_unit(left, right))
            fidelity += repaired.get((CODE[left], CODE[right]), 0) / 4
    return fidelity


def covariant_decoder(ratio, transfer):
    return [
        {(0, 0): sqrt(1 - ratio * transfer), (3, 3): 1},
        {(0, 1): sqrt(transfer)},
        {(1, 0): sqrt(ratio * transfer)},
        {(1, 1): sqrt(1 - transfer), (2, 2): 1},
    ]


def paired_rotation_unitary(labels, pairs, transfer):
    unitary = {(label, label): 1 for label in labels}
    diagonal, off_diagonal = sqrt(1 - transfer), sqrt(transfer)
    used = set()
    for first, second in pairs:
        if first == second or first in used or second in used:
            raise AssertionError("rotation pairs must be disjoint")
        if first not in labels or second not in labels:
            raise AssertionError("rotation pair outside the system-bath basis")
        used.update((first, second))
        unitary[first, first] = diagonal
        unitary[second, second] = diagonal
        unitary[first, second] = -off_diagonal
        unitary[second, first] = off_diagonal
    check_trace_preserving([unitary], labels)
    for (target, source), amplitude in unitary.items():
        if amplitude and sum(target) != sum(source):
            raise AssertionError(f"nonconserving matrix element {source} -> {target}")
    return unitary


def induced_thermal_channel(bath_levels, pairs, ratio, transfer):
    labels = {(system, level) for system in SYSTEM for level in bath_levels}
    unitary = paired_rotation_unitary(labels, pairs, transfer)
    weights = gibbs_weights(bath_levels, ratio)
    kraus = defaultdict(dict)
    for ((target, output_bath), (source, input_bath)), amplitude in unitary.items():
        kraus[output_bath, input_bath][target, source] = amplitude * sqrt(weights[input_bath])
    return list(kraus.values())


def ladder_decoder(ladder_height, ratio, transfer):
    levels = range(ladder_height + 1)
    pairs = [((0, level), (1, level - 1)) for level in range(1, ladder_height + 1)]
    return induced_thermal_channel(levels, pairs, ratio, transfer)


def thermal_frontier(keep_code, ratio, top_mass, transfer):
    return keep_code + (1 - top_mass) * (
        (1 - keep_code - keep_code * ratio) * transfer
        + 2 * keep_code * ratio * (sqrt(1 - transfer) - 1)
    ) / 4


def covariant_frontier(keep_code, ratio, transfer):
    return (
        2 * keep_code
        + (1 - keep_code - keep_code * ratio) * transfer
        + 2 * keep_code * sqrt(1 - ratio * transfer)
    ) / 4


def test_flagship():
    ratio = Fraction(1, 3)
    keep_code = Fraction(1, 2)

    def noise(left, right):
        return syndrome_matrix_unit(left, right, keep_code)

    decoder = covariant_decoder(ratio, 1)
    check_covariant_gibbs(decoder, ratio)
    expected_covariant = 1 / 3 + sqrt(2 / 3) / 4
    close(choi_fidelity(decoder, noise), expected_covariant, "flagship CGP optimum")
    close(channel(decoder, noise(1, 1))[3, 3], Fraction(1, 2), "worst logical basis input")

    observed = []
    for height in range(8):
        weights = gibbs_weights(range(height + 1), ratio)
        decoder = ladder_decoder(height, ratio, Fraction(3, 4))
        check_covariant_gibbs(decoder, ratio)
        expected_thermal = Fraction(1, 2) + (1 - weights[height]) / 48
        close(choi_fidelity(decoder, noise), expected_thermal, "finite-ladder Choi fidelity")
        close(
            thermal_frontier(keep_code, ratio, weights[height], Fraction(3, 4)),
            expected_thermal,
            "finite-bath scalar optimum",
        )
        if not expected_thermal < Fraction(25, 48) < expected_covariant:
            raise AssertionError("flagship ordering must hold at every tested finite height")
        observed.append(str(expected_thermal))

    print(f"Flagship CGP optimum: {expected_covariant:.12f}")
    print(f"Flagship thermal supremum: {Fraction(25, 48)}")
    print("Exact finite-ladder fidelities for bath dimensions 1 through 8: " + ", ".join(observed))


def test_parameter_family():
    cases = 0
    for ratio in (Fraction(1, 5), Fraction(1, 3), Fraction(2, 3), Fraction(4, 5)):
        for keep_code in (Fraction(1, 5), Fraction(2, 5), Fraction(1, 2), Fraction(3, 4)):
            # For equispaced system energies, the other Gibbs ratio is 1/ratio.
            if keep_code < ratio / (1 + ratio):
                continue

            def noise(left, right):
                return syndrome_matrix_unit(left, right, keep_code)

            coefficient = 1 - keep_code - keep_code * ratio
            critical_ratio = keep_code * ratio
            thermal_transfer = 0
            if coefficient > critical_ratio:
                thermal_transfer = 1 - (critical_ratio / coefficient) ** 2
            covariant_transfer = min(1, thermal_transfer / ratio)
            thermal_limit = thermal_frontier(keep_code, ratio, 0, thermal_transfer)
            cgp_limit = covariant_frontier(keep_code, ratio, covariant_transfer)
            for step in range(101):
                trial = step / 100
                if thermal_frontier(keep_code, ratio, 0, trial) > thermal_limit + TOLERANCE:
                    raise AssertionError("thermal stationary point lost a grid comparison")
                if covariant_frontier(keep_code, ratio, trial) > cgp_limit + TOLERANCE:
                    raise AssertionError("CGP stationary point lost a grid comparison")
            close(
                choi_fidelity(covariant_decoder(ratio, covariant_transfer), noise),
                cgp_limit,
                "parameterized CGP overlap",
            )
            height = 4
            top_mass = top_chain_weight(height + 1, ratio)
            finite_decoder = ladder_decoder(height, ratio, thermal_transfer)
            close(
                choi_fidelity(finite_decoder, noise),
                thermal_frontier(keep_code, ratio, top_mass, thermal_transfer),
                "parameterized finite-ladder overlap",
            )
            if coefficient > critical_ratio and not cgp_limit > thermal_limit:
                raise AssertionError("the two classes must have a strict gap when transfer is useful")
            cases += 1
    print(f"Parameterized thermal and CGP optima: {cases} formula and dilation comparisons")


def top_chain_weight(dimension, ratio):
    return ratio ** (dimension - 1) / sum(ratio ** level for level in range(dimension))


def unmatched_mass(levels, gap, ratio):
    dimensions = Counter(levels)
    gibbs_partition = sum(ratio ** level for level in levels)
    return sum(
        (ratio ** level) * max(0, size - dimensions[level + gap])
        for level, size in dimensions.items()
    ) / gibbs_partition


def test_ambient_dimension_bound():
    # The step of two includes separate energy ladders with the same Gibbs weights.
    single_step_ratio = Fraction(2, 3)
    gap = 2
    thermal_ratio = single_step_ratio ** gap
    cases = 0
    for dimension in range(1, 8):
        bound = top_chain_weight(dimension, thermal_ratio)
        for energies in combinations_with_replacement(range(9), dimension):
            if unmatched_mass(energies, gap, single_step_ratio) < bound:
                raise AssertionError(f"too few unmatched bath inputs for {energies}")
            cases += 1
        ladder = range(0, gap * dimension, gap)
        if unmatched_mass(ladder, gap, single_step_ratio) != bound:
            raise AssertionError("the consecutive ladder must attain the unmatched-mass bound")
    print(f"Exact ambient-dimension rank bound: {cases} finite shell spectra checked")


def test_same_temperature_noise():
    ratio = Fraction(2, 3)
    keep_code = Fraction(2, 5)
    levels = range(7)
    weights = gibbs_weights(levels, ratio)
    pairs = [((0, level), (1, level - 1)) for level in range(1, 6)]
    pairs += [((3, level), (2, level + 1)) for level in range(1, 6)]
    transfer = Fraction(2059, 2110)
    if transfer * sum(weights[level] for level in range(1, 6)) != 1 - keep_code:
        raise AssertionError("seven-level thermal noise has the wrong error probability")
    noise = induced_thermal_channel(levels, pairs, ratio, transfer)
    check_covariant_gibbs(noise, ratio)

    def noisy_unit(left, right):
        return channel(noise, {(CODE[left], CODE[right]): 1})

    for left in range(2):
        for right in range(2):
            expected = syndrome_matrix_unit(left, right, keep_code, dephase_syndrome=True)
            check_matrix(noisy_unit(left, right), expected, "thermal noise on the code")

    decoder = covariant_decoder(ratio, Fraction(27, 50))
    check_covariant_gibbs(decoder, ratio)
    close(choi_fidelity(decoder, noisy_unit), Fraction(81, 200), "same-temperature CGP optimum")
    for height in (0, 1, 2, 4, 7):
        top_mass = top_chain_weight(height + 1, ratio)
        decoder = ladder_decoder(height, ratio, Fraction(9, 25))
        check_covariant_gibbs(decoder, ratio)
        expected = keep_code + (1 - top_mass) / 300
        close(choi_fidelity(decoder, noisy_unit), expected, "same-temperature thermal ladder")
    close(thermal_frontier(keep_code, ratio, 0, Fraction(9, 25)), Fraction(121, 300), "thermal supremum")
    print("Seven-level same-temperature noise: all four logical matrix units checked")
    print("Same-temperature CGP and thermal values: 81/200 and 121/300")


if __name__ == "__main__":
    test_flagship()
    test_parameter_family()
    test_ambient_dimension_bound()
    test_same_temperature_noise()
