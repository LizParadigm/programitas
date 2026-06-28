from ..modelos import (
    Color
)
from . import (
    ConfiguracionService as Dispositivo,
    ConexionService as Conexion,
)


class LucesLedService():
    def __init__(self):
        self.dispositivo = Dispositivo()
        self.conexion = Conexion(self.dispositivo.datos.ip, self.dispositivo.datos.puerto)

    def get_r(self):
        return self.dispositivo.datos.color_actual.r

    def get_g(self):
        return self.dispositivo.datos.color_actual.g

    def get_b(self):
        return self.dispositivo.datos.color_actual.b

    def get_intensidad(self):
        return self.dispositivo.datos.color_actual.intensidad

    def get_rgb(self):
        return self.dispositivo.datos.r, self.dispositivo.datos.g, self.dispositivo.datos.b

    def cambiar_color(self, r, g, b, intensidad=100):
        try:
            cmd = self.dispositivo.cambiar_color(r, g, b)
            self.conexion.enviar_color(cmd)
        except Exception as e:
            print("error: ", e)
