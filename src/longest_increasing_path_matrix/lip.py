"""Longest strictly-increasing path in a matrix, built from
scratch via DFS with memoization: finds the length of the longest
sequence of cells, each 4-directionally adjacent to the last, with
strictly increasing values - moving in any direction cell to cell
is allowed (unlike a path that must go only right/down), as long
as every step's value is strictly greater than the one before."""

from __future__ import annotations

__all__ = ["longest_increasing_path", "longest_increasing_path_cells", "MatrixError"]

_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class MatrixError(ValueError):
    pass


def _validate(matrix: list[list[int]]) -> None:
    if not matrix or not matrix[0]:
        return
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise MatrixError("all rows must have the same length")


def longest_increasing_path(matrix: list[list[int]]) -> int:
    """The length (in cells) of the longest strictly-increasing
    path in `matrix`, moving up/down/left/right between adjacent
    cells.

    `longest_from[(r, c)]` memoizes the longest increasing path
    starting at cell `(r, c)` - once computed, it never needs
    recomputing, because the answer starting from a given cell
    does not depend on how that cell was reached (there is no
    "visited" set threading through the recursion the way there
    would be for a path that can revisit cells; strict increase
    guarantees no cell is ever revisited within a single path).
    This turns what would otherwise be exponential path
    enumeration into O(rows * cols) work, since each cell's answer
    is computed exactly once.
    """
    _validate(matrix)
    if not matrix or not matrix[0]:
        return 0

    rows, cols = len(matrix), len(matrix[0])
    longest_from: dict[tuple[int, int], int] = {}

    def dfs(r: int, c: int) -> int:
        if (r, c) in longest_from:
            return longest_from[(r, c)]

        best = 1
        for dr, dc in _DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))

        longest_from[(r, c)] = best
        return best

    return max(dfs(r, c) for r in range(rows) for c in range(cols))


def longest_increasing_path_cells(matrix: list[list[int]]) -> list[tuple[int, int]]:
    """An actual longest increasing path, as a list of (row, col)
    cells in increasing order, using the same memoized DFS. There
    may be several paths of the same maximum length; this returns
    one of them."""
    _validate(matrix)
    if not matrix or not matrix[0]:
        return []

    rows, cols = len(matrix), len(matrix[0])
    longest_from: dict[tuple[int, int], int] = {}

    def dfs(r: int, c: int) -> int:
        if (r, c) in longest_from:
            return longest_from[(r, c)]

        best = 1
        for dr, dc in _DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))

        longest_from[(r, c)] = best
        return best

    best_cell = max(
        ((r, c) for r in range(rows) for c in range(cols)),
        key=lambda cell: dfs(*cell),
    )

    path = [best_cell]
    r, c = best_cell
    while longest_from[(r, c)] > 1:
        for dr, dc in _DIRECTIONS:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and matrix[nr][nc] > matrix[r][c]
                and longest_from[(nr, nc)] == longest_from[(r, c)] - 1
            ):
                path.append((nr, nc))
                r, c = nr, nc
                break

    return path
