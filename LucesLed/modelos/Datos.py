from dataclasses import dataclass
from . import (
    Color,
    ColorGuardado
)


@dataclass
class Datos:
    ip: str
    puerto: int
    encendido: bool
    color_actual: Color
    colores_guardados: list[ColorGuardado]

    def alternar_encendido(self) -> None:
        self.encendido = not self.encendido

    def cambiar_color_actual(self, nuevo: Color) -> None:
        self.color_actual = nuevo

    def añadir_color(self, id: int) -> None:
        nuevo_color = ColorGuardado(
            id=id,
            color=self.color_actual
        )
        self.colores_guardados.append(nuevo_color)

    def actualizar_color(self,id:int)->None:
        self.colores_guardados[id].color=self.color_actual

    def eliminar_color(self, id: int) -> None:
        self.colores_guardados.pop(id)
