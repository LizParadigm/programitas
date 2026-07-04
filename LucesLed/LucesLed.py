from PySide6.QtWidgets import (
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QFrame,
    QLineEdit,
    QSlider,
    QPushButton
)
from PySide6.QtCore import (
    Qt
)
from .servicios import ControladorService as control
from .ui import (
    ContenedorIzquierdo,
    ContenedorDerecho
)


class LucesLed(QFrame):
    def __init__(self):
        super().__init__()
        self.control = control()
        self.construir_interfaz()

    def construir_interfaz(self):
        self.construir_contenedor()
        self.construir_componente_izquierdo()
        self.construir_componente_derecho()

    def construir_contenedor(self):
        self.contenedor_lucesLed = QHBoxLayout()
        self.setLayout(self.contenedor_lucesLed)

    def construir_componente_izquierdo(self):
        self.componente_izquierdo = ContenedorIzquierdo(self.control)

        self.contenedor_lucesLed.addWidget(self.componente_izquierdo)

    def construir_componente_derecho(self):
        self.componente_derecho = ContenedorDerecho(self.control)
        self.contenedor_lucesLed.addWidget(self.componente_derecho)
