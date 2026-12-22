"""Longest increasing path in a matrix via DFS with memoization, built from scratch."""

from .lip import MatrixError, longest_increasing_path, longest_increasing_path_cells

__version__ = "0.1.0"

__all__ = ["longest_increasing_path", "longest_increasing_path_cells", "MatrixError"]
