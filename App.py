import sys
from PySide6.QtWidgets import QApplication
from VentanaPrincipal import VentanaPrincipal


def app():
    app = QApplication(sys.argv)

    principal_ventana = VentanaPrincipal()
    principal_ventana.show()

    sys.exit(app.exec())


from LucesLed.servicios.ControladorService import ControladorService


def inRange(v, i=False) -> bool:
    if not i:
        return 0 <= v <= 255
    else:
        return 0 <= v <= 100


def terminal():
    Controlador = ControladorService()
    print("Metodos:\n"
          "   1. cambiar color actual.")
    while True:
        accion = int(input("accion: "))
        match accion:
            case 1:
                color = input("color (r,b,g,)(intensidad): ")
                try:
                    r, g, b, i = [int(valor) for valor in color.split(",")]
                    if inRange(r) and inRange(g) and inRange(b) and inRange(i, True):
                        Controlador.cambiar_color(r, g, b, i)
                    else:
                        print("cambios no realizados. valor(es) por enzima del rango")
                except ValueError:
                    print(ValueError)

if __name__ == "__main__":
    app()
