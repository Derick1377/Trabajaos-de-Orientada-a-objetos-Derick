import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from modelos import Tenis, Venta


class Tienda:
    def __init__(self, archivo):
        self.archivo = Path(archivo)
        self.catalogo = [
            Tenis("Nike Air Force 1", 120),
            Tenis("Jordan 1", 150),
            Tenis("New Balance 550", 110),
            Tenis("Adidas Campus", 100),
        ]
        self.ventas = []

    def cargar(self):
        try:
            with self.archivo.open(encoding="utf-8") as entrada:
                datos = json.load(entrada)
        except FileNotFoundError:
            return
        if not isinstance(datos, list):
            raise ValueError("El archivo de ventas debe contener una lista.")
        ventas = [Venta.desde_datos(item) for item in datos]
        self.ventas = ventas

    def guardar(self):
        temporal = None
        try:
            with NamedTemporaryFile(mode="w", encoding="utf-8", dir=self.archivo.parent,
                                    delete=False) as salida:
                temporal = salida.name
                json.dump([venta.a_datos() for venta in self.ventas], salida,
                          ensure_ascii=False, indent=2)
            os.replace(temporal, self.archivo)
        finally:
            if temporal and os.path.exists(temporal):
                os.unlink(temporal)

    def registrar(self, opcion, tamano, cantidad):
        from modelos import validar_entero
        indice = validar_entero(opcion, 1, len(self.catalogo)) - 1
        venta = Venta(self.catalogo[indice], tamano, cantidad)
        self.ventas.append(venta)
        try:
            self.guardar()
        except OSError:
            self.ventas.pop()
            raise
        return venta
