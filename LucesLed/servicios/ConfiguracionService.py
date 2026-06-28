import json
from pathlib import Path
from dataclasses import asdict

from ..modelos import (
    Configuracion,
    ColorGuardado,
    Color,
)


class ConfiguracionService():

    def __init__(self):
        self.ruta = Path(__file__).resolve().parent.parent / "LedStatus.json"

        self.datos = self.cargar()

    def get_credenciales(self):
        return self.datos.ip, self.datos.puerto

    def cambiar_color(self, r, g, b, intensidad=100):
        cmd = self.datos.cambiar_color_actual(Color(r, g, b, intensidad))

        self.actualizar()
        return cmd


    def cargar(self) -> Configuracion:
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

        return Configuracion(
            ip=data["ip"],
            puerto=data["puerto"],
            color_actual=color_actual,
            colores_guardados=colores_guardados
        )


    def actualizar(self) -> None:
        data = {
            "ip": self.datos.ip,
            "puerto": self.datos.puerto,
            "actual": asdict(self.datos.color_actual),
            "guardados": [
                asdict(color_guardadp)
                for color_guardadp in self.datos.colores_guardados
            ]
        }

        with open(self.ruta, "w", encoding="utf-8") as datos:
            json.dump(data, datos, indent=2, ensure_ascii=False)
