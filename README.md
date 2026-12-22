# longest-increasing-path-matrix

Longest strictly-increasing path in a matrix, built entirely from
scratch via DFS with memoization: finds the length of the longest
sequence of 4-directionally-adjacent cells with strictly
increasing values, moving in any direction.

## Decisions worth knowing

- **Memoizing "longest increasing path starting from cell (r, c)"
  is valid with no explicit visited set**, unlike most path-search
  memoization. Normally revisiting a cell would require tracking
  which cells are already used; here, strict increase alone
  guarantees no cell is ever revisited within a single path (a
  path can never return to a cell with a value it has already
  strictly exceeded), so the answer from any given cell truly
  doesn't depend on how it was reached.
- **This turns exponential path enumeration into O(rows * cols)
  work**: without memoization, exploring every increasing path
  from every cell can revisit the same sub-problem exponentially
  many times; with it, each cell's answer is computed exactly once
  and reused by every path that reaches it.
- **Movement is 4-directional (up/down/left/right) and unordered**
  - a path can go in any direction at each step, not just right or
  down, as long as the next cell's value is strictly greater.

## Usage

```python
from longest_increasing_path_matrix import longest_increasing_path, longest_increasing_path_cells

matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
longest_increasing_path(matrix)        # 4
longest_increasing_path_cells(matrix)  # e.g. [(2, 1), (2, 0), (1, 0), (0, 0)]
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a hiking-elevation
scenario on a spiral grid (a full-length ascending path visiting
every cell), the two classic textbook examples, matrix validation,
and 60 random matrices matched against an exhaustive brute-force
exploration of every possible increasing path.

- `test_many_random_matrices_match_an_exhaustive_search` is the
  strongest available correctness check - confirming the memoized
  DFS never under- or over-counts, verified against literally
  exploring every increasing path from every starting cell.
- `test_the_reconstructed_path_is_strictly_increasing_and_adjacent`
  confirms the reconstructed path itself (not just its length) is
  genuinely valid: adjacent, strictly increasing, no repeats.

## Known limitations

- `longest_increasing_path_cells` returns one longest path when
  several exist of the same maximum length, chosen by the
  reconstruction's own tie-breaking order (the first qualifying
  neighbor found), not an enumeration of all of them.
- The matrix must be non-ragged (every row the same length);
  `MatrixError` is raised otherwise.
