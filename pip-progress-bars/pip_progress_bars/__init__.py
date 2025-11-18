"""
pip-progress-bars: Beautiful animated progress bars for pip installations
"""

__version__ = "1.0.0"
__author__ = "Muzammil Haider"
__email__ = "muzammilhaider444@gmail.com"

from .progress_bars import (
    SHAPES,
    COLOR_THEMES,
    ANIMATION_STYLES,
    ProgressBarRenderer
)

__all__ = [
    "SHAPES",
    "COLOR_THEMES", 
    "ANIMATION_STYLES",
    "ProgressBarRenderer"
]