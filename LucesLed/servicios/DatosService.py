import json
from pathlib import Path
from dataclasses import asdict
from ..modelos import (
    Datos,
    ColorGuardado,
    Color,
)


class DatosService():

    def __init__(self):
        self.ruta = Path(__file__).resolve().parent.parent / "LedStatus.json"

        self.datos = self.cargar()

    def alternar_encendido(self) -> None:
        self.datos.alternar_encendido()
        self.actualizar()

    def cambiar_color(self, color: Color) -> None:
        self.datos.cambiar_color_actual(color)
        self.actualizar()

    def añadir_color(self) -> None:
        id: int = len(self.datos.colores_guardados)
        self.datos.añadir_color(id)
        self.actualizar()

    def actualizar_color_guardado(self, id: int):
        self.datos.actualizar_color(id)
        self.actualizar()

    def eliminar_color(self, id: int) -> None:
        self.datos.eliminar_color(id)
        self.actualizar()

    def cargar(self) -> Datos:
        with open(self.ruta, "r", encoding="utf-8") as datos:
            data = json.load(datos)

        color_actual = Color(
            r=data["actual"]["r"],
            g=data["actual"]["g"],
            b=data["actual"]["b"],
            intensidad=data["actual"]["intensidad"]
        )

        colores_guardados = [
            ColorGuardado(
                id=item["id"],
                color=Color(
                    r=item["color"]["r"],
                    g=item["color"]["g"],
                    b=item["color"]["b"],
                    intensidad=item["color"]["intensidad"]
                )
            )
            for item in data["guardados"]
        ]

        return Datos(
            ip=data["ip"],
            puerto=data["puerto"],
            encendido=data["encendido"],
            color_actual=color_actual,
            colores_guardados=colores_guardados
        )

    def actualizar(self) -> None:
        data = {
            "ip": self.datos.ip,
            "puerto": self.datos.puerto,
            "encendido": self.datos.encendido,
            "actual": asdict(self.datos.color_actual),
            "guardados": [
                asdict(color_guardadp)
                for color_guardadp in self.datos.colores_guardados
            ]
        }

        with open(self.ruta, "w", encoding="utf-8") as datos:
            json.dump(data, datos, indent=2, ensure_ascii=False)
