import re
from typing import Callable, Generator


def num_gen(text: str) -> Generator[float, None, None]:
    """
    Extracts numbers from text and yields them one by one.
    Handles numbers using a both . and , as a separator (e.g: 12.34; 56,78).
    """    
    text = text.replace(',', '.')
    for i in re.finditer(r'\b\d+\.\d+\b|\b\d+\b', text):
        yield float(i.group())


def profit_sum(text: str, func: Callable) -> float:
    """Calculates the total sum using the provided generator function."""
    return sum(func(text))