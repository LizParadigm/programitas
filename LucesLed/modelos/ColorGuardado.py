from dataclasses import dataclass
from . import Color


@dataclass
class ColorGuardado:
    id: int
    color: Color
