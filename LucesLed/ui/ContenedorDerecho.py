from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel)
from ..servicios import ControladorService as Control
from LucesLed.servicios.EtiquetasController import EtiquetasController as controlEtiquetas
from .BotonEtiqueta import BotonEtiqueta as BtnEtiqueta
from importlib import import_module


class ContenedorDerecho(QWidget):
    def __init__(self, control: Control):
        super().__init__()
        self.control = control
        self.etiquetas = controlEtiquetas()
        self.botones = []
        self.construir_interfaz()

    def construir_interfaz(self):
        self.construir_contenedor()
        self.construir_contenedor_contendio()
        self.construir_contenedor_etiquetas()

    def construir_contenedor(self):
        self.contenedor_derecho = QHBoxLayout()
        self.setLayout(self.contenedor_derecho)

    def construir_contenedor_contendio(self):
        self.contenedor_contendio = QVBoxLayout()
        self.contenedor_derecho.addLayout(self.contenedor_contendio)

    def construir_contenedor_etiquetas(self):
        self.contenedor_etiquetas = QVBoxLayout()
        self.cargar_etiquetas()
        self.contenedor_derecho.addLayout(self.contenedor_etiquetas)

    def cargar_etiquetas(self):
        for etiqueta in self.etiquetas.etiquetas:
            btn = BtnEtiqueta(etiqueta)
            self.botones.append(btn)
            btn.abrir_etiqueta.connect(lambda archivo, estado, b=btn: self.cargar_contenido(archivo, estado, b))
            self.contenedor_etiquetas.addWidget(btn)

    def cargar_contenido(self, archivo: str, estado: bool, btn: BtnEtiqueta):
        self.limpiar_contenido()
        if estado:
            modulo =import_module(f"LucesLed.ui.etiquetas.{archivo}.{archivo}")
            clase=getattr(modulo, archivo)
            widget = clase(self.control)
            self.contenedor_contendio.addWidget(widget)
            for boton in self.botones:
                if boton is not btn:
                    boton.hide()
        else:
            for boton in self.botones:
                boton.show()

    def limpiar_contenido(self):
        while self.contenedor_contendio.count():
            contenido = self.contenedor_contendio.takeAt(0)
            widget = contenido.widget()
            if widget is not None:
                widget.deleteLater()
