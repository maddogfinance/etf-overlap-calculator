"""Transparent, dependency-free ETF holdings overlap calculation."""

from .calculator import OverlapResult, SharedPosition, calculate_overlap

__all__ = ["OverlapResult", "SharedPosition", "calculate_overlap"]
__version__ = "0.1.0"
