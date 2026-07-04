from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import QPushButton, QHBoxLayout, QLabel, QMenu
from ....modelos import ColorGuardado
from ....servicios import ControladorService as Control


class BotonColor(QPushButton):
    click_eliminar=Signal()
    def __init__(self, color: ColorGuardado, control: Control):
        super().__init__()
        self.id = color.id
        self.color = color.color
        self.control = control
        self.contenido = True

        self.ajustar_boton()

    def ajustar_boton(self):
        try:
            self.setProperty("id", self.id)
            self.setText(f"{self.color.r}, {self.color.g}, {self.color.b}")
            color = "white"
            if (0.299 * self.color.r) + (0.587 * self.color.g) + (0.114 * self.color.b) > 127:
                color = "black"
            self.setStyleSheet(f"""
            QPushButton{{
            background-color:rgb({self.color.r},{self.color.g},{self.color.b});
            color:{color};
            }}""")
        except Exception as e :
            print(e)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.RightButton:
            menu = QMenu(self)

            modificar = menu.addAction("Modificar")
            eliminar = menu.addAction("Eliminar")

            accion = menu.exec(event.globalPosition().toPoint())

            if accion == modificar:
                self.color = self.control.actualizar_color_guardado(self.id)
                self.ajustar_boton()
            elif accion == eliminar:
                self.control.eliminar_color(self.id)
                self.deleteLater()
                self.click_eliminar.emit()
        else:
            super().mousePressEvent(event)
