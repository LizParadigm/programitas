from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout
from ....servicios.ControladorService import ControladorService as Control
from ....modelos.ColorGuardado import ColorGuardado, Color
from .ColoresGuardadosService import ColoresGuardadosService as Servicio
from .BotonColor import BotonColor as BtnColor


class ColoresGuardados(QWidget):
    def __init__(self, control: Control):
        super().__init__()
        self.control = control
        self.servicio = Servicio()
        self.construir_interfaz()

    def construir_interfaz(self):
        self.construir_contenedor()
        self.construir_colores()
        self.construir_guardar()

    def construir_contenedor(self):
        self.contenedor_colores_guardados = QVBoxLayout()
        self.setLayout(self.contenedor_colores_guardados)

    def construir_colores(self):
        self.contenedor_colores = QVBoxLayout()
        self.actualizar_colores()
        self.contenedor_colores_guardados.addLayout(self.contenedor_colores)

    def actualizar_colores(self):
        self.colores_guardados = self.control.colores_guardados()
        for color in self.colores_guardados:
            self.construir_color(color)

    def construir_color(self, colorGuardado: ColorGuardado):
        self.boton_color = BtnColor(colorGuardado,self.control)
        self.boton_color.clicked.connect(lambda checked=False: self.control.cambiar_color_objeto(colorGuardado.color))
        self.boton_color.click_eliminar.connect(self.visibilidad_boton)
        self.contenedor_colores.addWidget(self.boton_color)

    def construir_guardar(self):
        def guardar():
            def limpiar_contenedor_colores():
                while self.contenedor_colores.count():
                    color_guardado = self.contenedor_colores.takeAt(0)
                    widget = color_guardado.widget()
                    if widget is not None:
                        widget.deleteLater()

            self.control.guardar_color()
            limpiar_contenedor_colores()
            self.actualizar_colores()
            self.visibilidad_boton()

        self.boton_guardar = QPushButton("+")
        self.boton_guardar.clicked.connect(guardar)
        self.visibilidad_boton()
        self.contenedor_colores_guardados.addWidget(self.boton_guardar)

    def visibilidad_boton(self):
        if len(self.colores_guardados) <= 9:
            self.boton_guardar.show()
        else:
            self.boton_guardar.hide()
