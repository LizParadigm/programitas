from ..modelos import (
    Color
)
from . import (
    DatosService as Persistencia,
    ConexionService as Conexion,
)
from .FuncionesService import FuncionesService as Util
from ..modelos import Protocolo


class ControladorService():
    def __init__(self):
        self.util = Util()
        self.persistencia = Persistencia()
        self.conexion = Conexion(self.persistencia.datos.ip, self.persistencia.datos.puerto)

    def alternar_encendido(self) -> None:
        try:
            cmd: bytes

            if self.persistencia.datos.encendido:
                self.persistencia.alternar_encendido()
                cmd = Protocolo.encender()
            else:
                self.persistencia.alternar_encendido()
                cmd = Protocolo.apagar()

            self.conexion.enviar(cmd)

        except Exception as e:
            print("error al encender/apagar: ", e)

    def cambiar_color(self, r, g, b, i):
        color = Color(r, g, b, i)
        self.cambiar_color_objeto(color)

    def cambiar_color_objeto(self, color: Color):
        print("color recibido: ", color)
        try:
            self.persistencia.cambiar_color(color)

            c_reg = self.util.regular(color)

            cmd = Protocolo.rgb(c_reg.r, c_reg.g, c_reg.b)
            print("color enviado: ", color)
            self.conexion.enviar(cmd)

        except Exception as e:
            print("error: ", e)

    def colores_guardados(self):
        return self.persistencia.datos.colores_guardados

    def guardar_color(self):
        self.persistencia.añadir_color()

    def actualizar_color_guardado(self, id: int)-> Color:
        self.persistencia.actualizar_color_guardado(id)
        return self.persistencia.datos.color_actual

    def eliminar_color(self,id:int):
        self.persistencia.eliminar_color(id)

    def get_r(self):
        return self.persistencia.datos.color_actual.r

    def get_g(self):
        return self.persistencia.datos.color_actual.g

    def get_b(self):
        return self.persistencia.datos.color_actual.b

    def get_intensidad(self):
        return self.persistencia.datos.color_actual.intensidad

    def get_rgb(self):
        return self.persistencia.datos.r, self.persistencia.datos.g, self.persistencia.datos.b
