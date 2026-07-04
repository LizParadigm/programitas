from pathlib import Path


class EtiquetasController():
    def __init__(self):
        self.ruta = Path("LucesLed/ui/etiquetas")
        self.etiquetas = []
        self.cargar_etiquetas()
        print(self.etiquetas)

    def cargar_etiquetas(self):
        # cada subcarpeta debera tener 2 archvios
        # nombre_de_subcarpeta.py y logo.png
        self.etiquetas = [
            carpeta
            for carpeta in self.ruta.iterdir()
            if carpeta.is_dir()
        ]
