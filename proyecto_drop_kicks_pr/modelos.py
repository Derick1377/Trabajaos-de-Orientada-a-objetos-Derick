from decimal import Decimal, InvalidOperation


def validar_entero(valor, minimo, maximo=None):
    try:
        numero = int(str(valor).strip())
    except (ValueError, TypeError):
        raise ValueError("Escribe un número entero.") from None
    if numero < minimo or (maximo is not None and numero > maximo):
        raise ValueError("El número está fuera del rango permitido.")
    return numero


def validar_precio(valor):
    try:
        precio = Decimal(str(valor))
        if not precio.is_finite() or precio <= 0 or precio != precio.quantize(Decimal("0.01")):
            raise ValueError("El precio debe ser positivo y tener hasta dos decimales.")
        return precio
    except InvalidOperation:
        raise ValueError("El precio no es válido.") from None


class Tenis:
    def __init__(self, nombre, precio):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del tenis es obligatorio.")
        self.nombre = nombre.strip()
        self._precio = validar_precio(precio)

    @property
    def precio(self):
        return self._precio


class Venta:
    TAMANOS = (6, 7, 8, 9, 10)

    def __init__(self, tenis, tamano, cantidad):
        if not isinstance(tenis, Tenis):
            raise ValueError("Selecciona unos tenis válidos.")
        self.tenis = tenis
        self.tamano = validar_entero(tamano, 6, 10)
        if self.tamano not in self.TAMANOS:
            raise ValueError("Ese tamaño no está disponible.")
        self.cantidad = validar_entero(cantidad, 1)

    @property
    def total(self):
        return self.tenis.precio * self.cantidad

    def resumen(self):
        return (f"Tenis: {self.tenis.nombre}\nTamaño: {self.tamano}\n"
                f"Cantidad: {self.cantidad}\nPrecio: ${self.tenis.precio:.2f}\n"
                f"Total: ${self.total:.2f}")

    def a_datos(self):
        return {"nombre": self.tenis.nombre, "precio": str(self.tenis.precio),
                "tamano": self.tamano, "cantidad": self.cantidad}

    @classmethod
    def desde_datos(cls, datos):
        if not isinstance(datos, dict):
            raise ValueError("La venta guardada tiene un formato incorrecto.")
        try:
            tenis = Tenis(datos["nombre"], datos["precio"])
            return cls(tenis, datos["tamano"], datos["cantidad"])
        except KeyError:
            raise ValueError("Faltan datos en una venta guardada.") from None
