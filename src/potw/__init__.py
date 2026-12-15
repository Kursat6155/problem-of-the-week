"""problem-of-the-week: weekly engineering micro-problems with machine-checked answers."""

from __future__ import annotations

from .data import load_answers, load_problems
from .solutions import SOLUTIONS

__all__ = ["SOLUTIONS", "load_answers", "load_problems", "__version__"]
__version__ = "0.1.0"
