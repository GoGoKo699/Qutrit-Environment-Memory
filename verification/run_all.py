"""Reproduce the finite qutrit recovery identities with integer arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


WORD_LENGTH = 4
FIELD_ORDER = 3
WORDS = tuple(product(range(FIELD_ORDER), repeat=WORD_LENGTH))
EDGES = tuple(combinations(range(WORD_LENGTH), 2))
SCORE_DENOMINATOR = 2 ** (WORD_LENGTH + 1)


def matrix(size, entry):
    return tuple(tuple(entry(row, col) for col in range(size)) for row in range(size))


def identity(size):
    return matrix(size, lambda row, col: int(row == col))


def transpose(value):
    return tuple(zip(*value))


def multiply(left, right):
    columns = transpose(right)
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns) for row in left)


def combine(left, right, left_scale=1, right_scale=1):
    return matrix(len(left), lambda row, col: left_scale * left[row][col] + right_scale * right[row][col])


def scale(value, factor):
    return tuple(tuple(factor * entry for entry in row) for row in value)


def kronecker(left, right):
    size = len(right)
    return matrix(
        len(left) * size,
        lambda row, col: left[row // size][col // size] * right[row % size][col % size],
    )


def trace(value):
    return sum(row[index] for index, row in enumerate(value))


def skew_generators():
    generators = []
    for index in range(3):
        a, b = (index + 1) % 3, (index + 2) % 3
        generators.append(matrix(3, lambda row, col: int((row, col) == (a, b)) - int((row, col) == (b, a))))
    return generators


def check_channel(generators):
    for a, b in product(range(3), repeat=2):
        unit = matrix(3, lambda row, col: int((row, col) == (a, b)))
        total = matrix(3, lambda row, col: 0)
        for generator in generators:
            total = combine(total, multiply(multiply(generator, unit), transpose(generator)))
        expected = combine(identity(3), transpose(unit), int(a == b), -1)
        assert total == expected, (a, b)


def check_bell_receiver(generators):
    bell_labels = tuple(product(range(3), repeat=2))
    for (shift, phase), (other_shift, other_phase) in product(bell_labels, repeat=2):
        # Powers of omega reduce by omega^2 = -1 - omega. The signed inner
        # product is represented by its integer coefficients in (1, omega).
        powers = [0, 0, 0]
        if shift == other_shift:
            for index in range(3):
                powers[((other_phase - phase) * index) % 3] += 1
        gram_entry = (powers[0] - powers[2], powers[1] - powers[2])
        assert gram_entry == (3 * int((shift, phase) == (other_shift, other_phase)), 0)

    correlated = (0, 4, 8)
    overlap = matrix(9, lambda row, col: int(row in correlated and col in correlated))
    swap = matrix(9, lambda row, col: int(divmod(row, 3) == divmod(col, 3)[::-1]))
    raw_branch = combine(overlap, swap, 1, -1)
    generators_sum = matrix(9, lambda row, col: 0)
    for generator in generators:
        generators_sum = combine(generators_sum, kronecker(generator, generator))
    assert raw_branch == generators_sum
    assert multiply(overlap, overlap) == scale(overlap, 3)
    assert multiply(raw_branch, raw_branch) == combine(identity(9), overlap)

    # The raw branch is 2 sqrt(3) times the normalized Bell Kraus
    # operator, and the recovery matrix below is twice the filter.
    twice_filter = combine(overlap, swap, 1, -2)
    assert multiply(twice_filter, raw_branch) == scale(identity(9), 2)
    assert multiply(twice_filter, twice_filter) == combine(identity(9), overlap, 4, -1)

    branch_success = Fraction(1, 12)
    assert len(bell_labels) * branch_success == Fraction(3, 4)
    # A group of orthogonal Bell labels has effect rank equal to its size.
    # A singleton can be reversed and the receiver discards larger groups.
    for messages in range(1, 11):
        if messages < 9:
            kept = messages - 1
            groups = tuple((label,) for label in bell_labels[:kept]) + (bell_labels[kept:],)
        else:
            groups = tuple((label,) for label in bell_labels)
        assert len(groups) <= messages
        assert tuple(label for group in groups for label in group) == bell_labels
        success = sum(len(group) == 1 for group in groups) * branch_success
        expected = Fraction(messages - 1, 12) if messages < 9 else Fraction(3, 4)
        assert success == expected


def check_skew_structure(generators):
    for index, generator in enumerate(generators):
        assert transpose(generator) == scale(generator, -1)
        a, b = (index + 1) % 3, (index + 2) % 3
        expected_entries = {
            (4 * a, 4 * b): 1,
            (4 * b, 4 * a): 1,
            (3 * a + b, 3 * b + a): -1,
            (3 * b + a, 3 * a + b): -1,
        }
        expected = matrix(9, lambda row, col: expected_entries.get((row, col), 0))
        assert kronecker(generator, generator) == expected

    for generator in generators[:2]:
        # Both generators connect a two-dimensional sector to one basis
        # line. Arbitrary coefficients acting on later uses preserve the cut.
        assert all(generator[a][b] == 0 for a, b in product(range(2), repeat=2))
        assert generator[2][2] == 0

    raw_product = kronecker(generators[0], generators[0])
    gram = multiply(transpose(raw_product), raw_product)
    assert multiply(gram, gram) == gram
    assert trace(gram) == 4


def check_qubit_memory(generators):
    total_gram = matrix(9, lambda row, col: 0)
    for omission, column, sign in product(range(3), range(3), (-1, 1)):
        a, b = (omission + 1) % 3, (omission + 2) % 3
        next_column = (column + 1) % 3
        entries = {3 * a + column: 1, 3 * b + next_column: sign}
        outer = matrix(9, lambda row, col: entries.get(row, 0) * entries.get(col, 0))
        total_gram = combine(total_gram, outer)

        # The effect vector is half the integer vector above. Thus the
        # conditional Kraus operator is one quarter of this raw branch.
        raw_branch = combine(
            kronecker(generators[a], generators[column]),
            kronecker(generators[b], generators[next_column]),
            1,
            sign,
        )
        gram = multiply(transpose(raw_branch), raw_branch)
        square = multiply(gram, gram)
        cube = multiply(square, gram)
        assert cube == combine(square, gram, 3, -2)
        assert trace(gram) == 8
        assert trace(square) == 12

    assert total_gram == scale(identity(9), 4)


def orthogonal_word_indices():
    return tuple(
        tuple(
            index for index, word in enumerate(WORDS)
            if sum(a * b for a, b in zip(label, word)) % FIELD_ORDER == 0
        )
        for label in WORDS
    )


def adjacency_matrix(edge_weights):
    graph = [[0] * WORD_LENGTH for _ in range(WORD_LENGTH)]
    for (left, right), weight in zip(EDGES, edge_weights):
        graph[left][right] = graph[right][left] = weight
    return graph


def central_schmidt_rank(graph):
    top_left, top_right = graph[0][2:]
    bottom_left, bottom_right = graph[1][2:]
    determinant = top_left * bottom_right - top_right * bottom_left
    if determinant % FIELD_ORDER:
        return 9
    return 3 if any((top_left, top_right, bottom_left, bottom_right)) else 1


def spectrum_numerators(graph, orthogonal_indices):
    coefficients = []
    for word in WORDS:
        weight = sum(
            bool(letter or sum(a * b for a, b in zip(row, word)) % FIELD_ORDER)
            for letter, row in zip(word, graph)
        )
        coefficients.append((-1) ** weight * 2 ** (WORD_LENGTH - weight))

    # Contributions from paired characters are real. Twice the real
    # character is 2 at zero and -1 otherwise, or 3*indicator - 1.
    total = sum(coefficients)
    return [
        3 * sum(coefficients[index] for index in indices) - total
        for indices in orthogonal_indices
    ]


def check_four_use_graphs():
    orthogonal_indices = orthogonal_word_indices()
    census = Counter()
    for edge_weights in product(range(FIELD_ORDER), repeat=len(EDGES)):
        graph = adjacency_matrix(edge_weights)
        spectrum = spectrum_numerators(graph, orthogonal_indices)
        minimum = min(spectrum)
        assert minimum >= 0
        assert sum(spectrum) == len(WORDS) * SCORE_DENOMINATOR
        census[central_schmidt_rank(graph), minimum] += 1

    assert census == {
        (1, 0): 5, (1, 18): 4,
        (3, 0): 136, (3, 18): 152,
        (9, 0): 120, (9, 18): 312,
    }

    path_edges = {(0, 1), (1, 2), (2, 3)}
    path = adjacency_matrix(int(edge in path_edges) for edge in EDGES)
    assert central_schmidt_rank(path) == 3
    assert Counter(spectrum_numerators(path, orthogonal_indices)) == {18: 64, 72: 13, 126: 4}


def main():
    if not __debug__:
        raise RuntimeError("Run verification without Python optimization so assertions are enabled.")
    generators = skew_generators()
    check_channel(generators)
    check_bell_receiver(generators)
    check_skew_structure(generators)
    check_qubit_memory(generators)
    check_four_use_graphs()
    print("Verified 9 channel matrix units, 9 Bell outcomes and the seed filter, the skew blocks, and 18 qubit-memory effects.")
    print("Verified 729 weighted four-qutrit graph seeds and the connected path spectrum.")


if __name__ == "__main__":
    main()
