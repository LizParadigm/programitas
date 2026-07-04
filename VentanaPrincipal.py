from PySide6.QtWidgets import (
    QMainWindow,
    QWidget, QVBoxLayout,
)
from LucesLed.LucesLed import LucesLed as componente


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("E N C L A V E")
        self.showMinimized()

        self.construir_interfaz()

    def construir_interfaz(self) -> None:
        self.construir_widget_central()
        self.cargar_componente()

    def construir_widget_central(self) -> None:
        widget_central = QWidget()
        widget_central.setObjectName("widget_central")
        self.widget_central = widget_central

        self.layout_central = QVBoxLayout()
        self.widget_central.setLayout(self.layout_central)

        self.setCentralWidget(widget_central)

    def cargar_componente(self):
        self.luces_led = componente()
        self.layout_central.addWidget(self.luces_led)
