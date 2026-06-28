from dataclasses import dataclass

from . import (
    Color,
    ColorGuardado
)


@dataclass
class Configuracion:
    ip: str
    puerto: int
    color_actual: Color
    colores_guardados: list[ColorGuardado]

    def cambiar_color_actual(self, nuevo: Color) -> str:
        self.color_actual = nuevo

        cmd = self.color_actual.RGB(nuevo.r,nuevo.g,nuevo.b,nuevo.intensidad)

        return cmd

    def guardar_color(self, color: Color) -> None:
        if len(self.colores_guardados) < 6:
            nuevo_color = ColorGuardado(
                id=len(self.colores_guardados) + 1,
                color=color
            )
            self.colores_guardados.append(nuevo_color)

    def eliminar_color(self, id: int) -> None:
        self.colores_guardados = [
            item
            for item in self.colores_guardados
            if item.id != id
        ]
