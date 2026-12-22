import random

import pytest

from longest_increasing_path_matrix import (
    MatrixError,
    longest_increasing_path,
    longest_increasing_path_cells,
)


def _brute_force(matrix):
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    best = 0

    def explore(r, c, visited):
        nonlocal best
        best = max(best, len(visited))
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and matrix[nr][nc] > matrix[r][c]
                and (nr, nc) not in visited
            ):
                explore(nr, nc, visited | {(nr, nc)})

    for r in range(rows):
        for c in range(cols):
            explore(r, c, {(r, c)})
    return best


class TestKnownExamples:
    def test_a_classic_example(self):
        matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        assert longest_increasing_path(matrix) == 4

    def test_another_classic_example(self):
        matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]
        assert longest_increasing_path(matrix) == 4

    def test_a_single_cell(self):
        assert longest_increasing_path([[7]]) == 1

    def test_an_empty_matrix(self):
        assert longest_increasing_path([]) == 0
        assert longest_increasing_path([[]]) == 0


class TestMatrixValidation:
    def test_ragged_rows_are_rejected(self):
        with pytest.raises(MatrixError):
            longest_increasing_path([[1, 2], [3]])


class TestReconstructedPathIsValid:
    def test_the_reconstructed_path_is_strictly_increasing_and_adjacent(self):
        rng = random.Random(3)
        for _ in range(60):
            rows, cols = rng.randint(1, 5), rng.randint(1, 5)
            matrix = [[rng.randint(0, 5) for _ in range(cols)] for _ in range(rows)]
            cells = longest_increasing_path_cells(matrix)
            assert len(cells) == longest_increasing_path(matrix)
            values = [matrix[r][c] for r, c in cells]
            assert values == sorted(values)
            assert len(set(values)) == len(values)
            for (r1, c1), (r2, c2) in zip(cells, cells[1:]):
                assert abs(r1 - r2) + abs(c1 - c2) == 1


class TestRandomStressAgainstBruteForce:
    def test_many_random_matrices_match_an_exhaustive_search(self):
        """The core correctness property: the memoized DFS length
        must match an exhaustive exploration of every possible
        increasing path from every starting cell - confirming that
        memoizing "longest increasing path starting here" is valid
        even though there's no explicit visited-set threading
        through the recursion (strict increase alone guarantees no
        cell is ever revisited within a single path)."""
        rng = random.Random(1)
        for _ in range(60):
            rows, cols = rng.randint(1, 5), rng.randint(1, 5)
            matrix = [[rng.randint(0, 5) for _ in range(cols)] for _ in range(rows)]
            assert longest_increasing_path(matrix) == _brute_force(matrix)
