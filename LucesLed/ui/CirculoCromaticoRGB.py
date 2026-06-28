import math
from PySide6.QtWidgets import (
    QApplication,
    QWidget
)
from PySide6.QtGui import (
    QPainter,
    QColor,
    # QPen
)
from PySide6.QtCore import (
    QSize,
    Qt,
    QPoint,
    Signal
)


class CirculoCromaticoRGB(QWidget):
    rgb_nuevo = Signal(int, int, int)

    def __init__(self, r, g, b, parent=None):
        super().__init__(parent)
        self.rgb = r, g, b

    def paintEvent(self, event):
        pincel = QPainter(self)
        pincel.setRenderHint(QPainter.RenderHint.Antialiasing)

        centro, radio_exterior = self.datos_clave()
        for rango in range(radio_exterior, 0, -1):
            t = rango / radio_exterior
            for angulo in range(360):
                color = self.color(angulo, int(255 * t), 255)

                pincel.setPen(color)
                pincel.drawPoint(
                    centro.x() + int(rango * math.cos(math.radians(angulo))),
                    centro.y() - int(rango * math.sin(math.radians(angulo)))
                )

    def mousePressEvent(self, event):
        centro, radio_exterior = self.datos_clave()
        x = event.position().x() - centro.x()
        y = event.position().y() - centro.y()

        distancia = math.hypot(x, y)

        if distancia > radio_exterior:
            return
        angulo = math.degrees(math.atan2(-y, x))
        angulo = (angulo + 360) % 360
        tramo = distancia / radio_exterior
        color = self.color(angulo, int(255 * tramo), 255)
        r = color.red()
        g = color.green()
        b = color.blue()

        # Copiar al portapapeles

        # QApplication.clipboard().setText(rgb)
        print(f"RGB: {r, g, b}")
        self.guardar_RGB(r, g, b)

    def datos_clave(self):
        centro = QPoint(self.width() // 2, self.height() // 2)
        radio_exterior = min(self.width(), self.height()) // 2 - 20
        return centro, radio_exterior

    def color(self, angulo, s=255, v=255):
        color = QColor.fromHsv(int(angulo), s, v)
        return color

    def guardar_RGB(self, r, g, b):
        self.rgb = r, g, b
        self.rgb_nuevo.emit(r, g, b)
