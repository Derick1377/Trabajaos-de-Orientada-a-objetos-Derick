import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from modelos import Tenis, Venta
from tienda import Tienda


class PruebasDropKicks(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(self.carpeta.cleanup)
        self.archivo = Path(self.carpeta.name) / "ventas.json"
        self.tienda = Tienda(self.archivo)

    def test_total(self):
        venta = self.tienda.registrar("1", "8", "2")
        self.assertEqual(venta.total, Decimal("240"))
        self.assertIn("Total: $240.00", venta.resumen())

    def test_datos_invalidos(self):
        for opcion, tamano, cantidad in [("x", 8, 1), (5, 8, 1), (1, 11, 1), (1, 8, 0), (1, 8, "a")]:
            with self.subTest(datos=(opcion, tamano, cantidad)):
                with self.assertRaises(ValueError):
                    self.tienda.registrar(opcion, tamano, cantidad)
        self.assertEqual(self.tienda.ventas, [])
        self.assertFalse(self.archivo.exists())

    def test_guardar_y_recuperar(self):
        self.tienda.registrar(2, 9, 1)
        otra = Tienda(self.archivo)
        otra.cargar()
        self.assertEqual(otra.ventas[0].total, Decimal("150"))
        self.assertEqual(otra.ventas[0].tenis.nombre, "Jordan 1")

    def test_archivo_invalido(self):
        self.archivo.write_text('{"error": true}', encoding="utf-8")
        with self.assertRaises(ValueError):
            self.tienda.cargar()
        self.assertEqual(self.tienda.ventas, [])

    def test_precio_invalido(self):
        for precio in ("NaN", "-1", "0", "1.234"):
            with self.subTest(precio=precio):
                with self.assertRaises(ValueError):
                    Tenis("Ejemplo", precio)

    def test_fallo_al_guardar(self):
        tienda = Tienda(Path(self.carpeta.name) / "no_existe" / "ventas.json")
        with self.assertRaises(OSError):
            tienda.registrar(1, 8, 1)
        self.assertEqual(tienda.ventas, [])


if __name__ == "__main__":
    unittest.main()
