# DROP KICKS PR

Programa en Python para registrar compras de tenis y consultar las ventas guardadas. Sale del programa `trabajo_ventas_tenis.py` que hice durante el semestre.

## Qué hace

- Muestra los modelos y precios disponibles.
- Permite seleccionar tamaño y cantidad.
- Calcula el total y muestra el resumen de compra.
- Guarda las ventas en un archivo local y permite consultarlas.

## Requisitos

Python 3.10 o superior. No necesita instalar bibliotecas externas.

## Cómo usarlo

1. Abre una terminal en la carpeta `proyecto_drop_kicks_pr`.
2. Ejecuta `python main.py` (en algunos equipos se usa `python3 main.py`).
3. Selecciona registrar compra, ver ventas o salir.

Por ejemplo, si seleccionas Nike Air Force 1, tamaño 8 y cantidad 2, el total será $240.00.

Las ventas se guardan en `ventas.json` en la misma carpeta. Ese archivo es local y está excluido de Git para evitar publicar datos de ventas.

## Organización del código

- `main.py` muestra el menú y recibe las opciones.
- `modelos.py` contiene las clases `Tenis` y `Venta`, y las validaciones de datos.
- `tienda.py` contiene la clase `Tienda`, que registra, guarda y recupera ventas.
- `pruebas_drop_kicks.py` contiene las pruebas del programa.

## Seguridad y errores

El programa comprueba que las opciones, los tamaños y las cantidades sean válidos. Si el archivo guardado tiene un formato incorrecto, avisa antes de continuar. Al guardar, usa un archivo temporal para reducir el riesgo de dejar datos incompletos.

## Pruebas

Desde la misma carpeta, ejecuta `python -m unittest -v pruebas_drop_kicks`.

## Versión final

Entrega 1 del proyecto final de TESI 2105. Esta versión conserva la idea original de ventas de tenis y añade clases, validaciones y un historial local de ventas.
