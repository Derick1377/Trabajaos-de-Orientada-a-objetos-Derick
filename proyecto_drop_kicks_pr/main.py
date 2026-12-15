from pathlib import Path

from modelos import validar_entero
from tienda import Tienda


def mostrar_catalogo(tienda):
    print("\n--- Tenis disponibles ---")
    for numero, tenis in enumerate(tienda.catalogo, 1):
        print(f"{numero}. {tenis.nombre} - ${tenis.precio:.2f}")


def nueva_venta(tienda):
    mostrar_catalogo(tienda)
    opcion = input("Selecciona el número del tenis\n> ")
    print("Tamaños disponibles: 6, 7, 8, 9 y 10")
    tamano = input("Escribe el tamaño\n> ")
    cantidad = input("Escribe la cantidad\n> ")
    try:
        venta = tienda.registrar(opcion, tamano, cantidad)
    except ValueError as error:
        print("No se registró la venta.", error)
    except OSError:
        print("No se pudo guardar la venta. Revisa el acceso al archivo.")
    else:
        print("\n--- Resumen de compra ---")
        print(venta.resumen())


def ver_ventas(tienda):
    if not tienda.ventas:
        print("Todavía no hay ventas registradas.")
        return
    for numero, venta in enumerate(tienda.ventas, 1):
        print(f"\nVenta {numero}")
        print(venta.resumen())


def main():
    tienda = Tienda(Path(__file__).with_name("ventas.json"))
    try:
        tienda.cargar()
    except (OSError, ValueError):
        print("No se pudo leer el archivo de ventas. Revisa su contenido antes de continuar.")
        return
    while True:
        print("\n--- DROP KICKS PR ---")
        print("1. Registrar compra")
        print("2. Ver ventas")
        print("3. Salir")
        opcion = input("> ")
        try:
            opcion = validar_entero(opcion, 1, 3)
        except ValueError as error:
            print(error)
            continue
        if opcion == 1:
            nueva_venta(tienda)
        elif opcion == 2:
            ver_ventas(tienda)
        else:
            print("Gracias por usar DROP KICKS PR.")
            break


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma cerrado.")
