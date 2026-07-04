from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QPushButton, QHBoxLayout, QLabel


class BotonEtiqueta(QPushButton):
    abrir_etiqueta = Signal(str, bool)

    def __init__(self, carpeta):
        super().__init__()
        self.carpeta = carpeta
        self.nombre = self.carpeta.name
        self.estado = False

        self.clicked.connect(self.cargado)

        self.construir_interfaz()

    def construir_interfaz(self):
        self.construir_contenedor()

    def construir_contenedor(self):
        def ajustar_boton():
            self.setText(self.carpeta.name)

        self.contenedor_boton = QHBoxLayout(self)

        ajustar_boton()

        self.setLayout(self.contenedor_boton)



    def cargado(self):
        self.estado = not self.estado

        self.abrir_etiqueta.emit(self.nombre, self.estado)
