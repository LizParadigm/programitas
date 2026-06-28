from dataclasses import dataclass
from . import Color


@dataclass
class ColorActual:
    color: Color
    i: int
