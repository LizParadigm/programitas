from PySide6.QtWidgets import (
    QWidget,
    # QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QFrame,
    QLineEdit,
    QSlider,
)
# from PySide6.QtGui import(
#     QPainter
# )
from PySide6.QtCore import (
    Qt,
    QPoint
)
from .ui.CirculoCromaticoRGB import CirculoCromaticoRGB
from .servicios import LucesLedService as control


class LucesLed(QFrame):
    def __init__(self):
        super().__init__()
        self.control = control()
        self.cargar_colores()
        self.construir_interfaz()

    def resizeEvent(self, event):
        super().resizeEvent(event)

        ancho = self.contenedor_rgb_i.geometry().width()
        self.circulo_cromatico_RGB.resize(ancho, ancho)
        if self.primera_vez:
            self.circulo_cromatico_RGB.setMinimumSize(ancho, ancho)
            self.primera_vez = False

    def construir_interfaz(self):
        self.construir_contenedor()
        self.construir_input_RGB_I()
        self.construir_circulo_cromatico_RGB()

    def construir_contenedor(self):
        self.contenedor_lucesLed = QVBoxLayout()
        self.setLayout(self.contenedor_lucesLed)

    def construir_input_RGB_I(self):
        self.contenedor_rgb_i = QVBoxLayout()

        def construir_RGB():
            def r_line_edit(valor):
                self.r = int(valor)
                self.actualizar_valor()

            def g_line_edit(valor):
                self.g = int(valor)
                self.actualizar_valor()

            def b_line_edit(valor):
                self.b = int(valor)
                self.actualizar_valor()

            self.contenedor_rgb = QHBoxLayout()
            self.input_R = QLineEdit()
            self.input_R.setPlaceholderText("R")
            self.input_R.setText(str(self.r))
            self.contenedor_rgb.addWidget(self.input_R)

            self.input_G = QLineEdit()
            self.input_G.setPlaceholderText("G")
            self.input_G.setText(str(self.g))
            self.contenedor_rgb.addWidget(self.input_G)

            self.input_B = QLineEdit()
            self.input_B.setPlaceholderText("B")
            self.input_B.setText(str(self.b))
            self.contenedor_rgb.addWidget(self.input_B)

            self.input_R.textChanged.connect(r_line_edit)
            self.input_G.textChanged.connect(g_line_edit)
            self.input_B.textChanged.connect(b_line_edit)

            self.contenedor_rgb_i.addLayout(self.contenedor_rgb)

        def construir_I():
            def lbl_valor(valor):
                self.lbl_valor.setText(str(valor))

            self.contenedor_i = QVBoxLayout()

            self.contenedor_i_interno = QHBoxLayout()
            self.contenedor_i.addLayout(self.contenedor_i_interno)

            self.lbl_valor = QLabel("valor")
            self.contenedor_i.addWidget(self.lbl_valor)

            lbl_0 = QLabel("0")
            self.contenedor_i_interno.addWidget(lbl_0)

            self.slider_i = QSlider(Qt.Horizontal)
            self.contenedor_i_interno.addWidget(self.slider_i)
            self.slider_i.setRange(0, 100)
            self.slider_i.setValue(0)
            self.slider_i.valueChanged.connect(lbl_valor)

            lbl_100 = QLabel("100")
            self.contenedor_i_interno.addWidget(lbl_100)

            self.contenedor_rgb_i.addLayout(self.contenedor_i)

        construir_RGB()
        construir_I()

        self.contenedor_lucesLed.addLayout(self.contenedor_rgb_i)

    def construir_circulo_cromatico_RGB(self):
        def rgb_circulo_cromatico(r, g, b):
            self.input_R.setText(str(r))
            self.input_G.setText(str(g))
            self.input_B.setText(str(b))

            self.cargar_colores(r, g, b)
            self.actualizar_valor()

        self.primera_vez = True

        self.contenedor_circulo_cromatico_RGB = QVBoxLayout()

        self.circulo_cromatico_RGB = CirculoCromaticoRGB(self.r, self.g, self.b)
        self.circulo_cromatico_RGB.rgb_nuevo.connect(rgb_circulo_cromatico)

        self.contenedor_circulo_cromatico_RGB.addWidget(self.circulo_cromatico_RGB)

        self.contenedor_lucesLed.addLayout(self.contenedor_circulo_cromatico_RGB)

    def cargar_colores(self, r=None, g=None, b=None, i=100):
        if r is None or g is None or b is None:
            r = self.control.get_r()
            g = self.control.get_g()
            b = self.control.get_b()

        self.r = r
        self.g = g
        self.b = b

    def actualizar_valor(self):
        self.control.cambiar_color(
            int(self.input_R.text()),
            int(self.input_G.text()),
            int(self.input_B.text()),
        )
