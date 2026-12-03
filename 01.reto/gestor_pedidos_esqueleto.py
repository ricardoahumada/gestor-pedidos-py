"""Reto integrador del módulo 4: mini-gestor de pedidos (esqueleto).

Este archivo es la plantilla. Cópialo a `gestor_pedidos.py`, en esta
misma carpeta, y rellena los TODO en el orden de los hitos:

    Hito 1 - Clases y composición ......... TODO 1.1 a 1.8
    Hito 2 - Persistencia y exportación ... TODO 2.1 a 2.5
    Hito 3 - Consola ...................... TODO 3.1 a 3.6

Mientras un TODO siga sin resolver, verás un `NotImplementedError` con
el número del TODO pendiente. Es normal: señala el siguiente hueco.

Ejecuta siempre desde esta carpeta:

    python gestor_pedidos.py

Solo contenidos de M1 a M4: sin map, filter, lambda, comprensiones,
sorted() ni paquetes externos.
"""

import csv
import json
from pathlib import Path


# ---------------------------------------------------------------------------
# HITO 1 - Clases y composición
# ---------------------------------------------------------------------------


class Cliente:
    """Cliente de la tienda."""

    def __init__(self, nombre, email, ciudad):
        # TODO 1.1 - Guarda los tres argumentos como atributos.
        raise NotImplementedError(
            'TODO 1.1: asigna nombre, email y ciudad a self'
        )

    def saludo(self):
        """Devuelve 'Hola, soy <nombre> de <ciudad>'."""
        # TODO 1.2 - Devuelve el saludo con un f-string.
        raise NotImplementedError('TODO 1.2: implementa saludo()')

    def __str__(self):
        """Devuelve nombre y email, por ejemplo 'Ana <ana@correo.es>'."""
        # TODO 1.3 - Usa un f-string con nombre y email.
        raise NotImplementedError('TODO 1.3: implementa __str__()')


class LineaPedido:
    """Una línea del pedido: producto, precio unitario y cantidad."""

    def __init__(self, producto, precio, cantidad):
        # TODO 1.4 - Guarda los tres argumentos como atributos.
        raise NotImplementedError(
            'TODO 1.4: asigna producto, precio y cantidad a self'
        )

    def subtotal(self):
        """Devuelve el precio multiplicado por la cantidad."""
        # TODO 1.5 - Multiplica los dos atributos y devuelve el valor.
        raise NotImplementedError('TODO 1.5: implementa subtotal()')


class Pedido:
    """Un pedido: identificador, cliente y lista de líneas."""

    def __init__(self, id, cliente, lineas):
        # TODO 1.6 - Guarda el id, el cliente y la lista de líneas.
        raise NotImplementedError(
            'TODO 1.6: asigna id, cliente y lineas a self'
        )

    def total(self):
        """Suma el subtotal de todas las líneas."""
        # TODO 1.7 - Recorre self.lineas con un for y acumula los
        # subtotales en una variable que empieza en 0.0.
        raise NotImplementedError('TODO 1.7: implementa total()')

    def numero_articulos(self):
        """Suma la cantidad de todas las líneas."""
        # TODO 1.8 - Igual que total(), pero acumulando cantidades.
        raise NotImplementedError('TODO 1.8: implementa numero_articulos()')

    # HITO 2 - Este método se rellena en el hito 2.

    def a_diccionario(self):
        """Convierte el pedido en un diccionario listo para JSON.

        Debe devolver esta forma, con una entrada por línea:

            {
                'id': ...,
                'cliente': {'nombre': ..., 'email': ..., 'ciudad': ...},
                'lineas': [
                    {'producto': ..., 'precio': ..., 'cantidad': ...},
                ],
            }
        """
        # TODO 2.1 - Construye la lista de líneas y el diccionario.
        raise NotImplementedError('TODO 2.1: implementa a_diccionario()')


# ---------------------------------------------------------------------------
# HITO 2 - Persistencia y exportación
# ---------------------------------------------------------------------------


def construir_pedido(datos):
    """Reconstruye un Pedido a partir de un diccionario como el del JSON.

    `datos` tiene la misma forma que devuelve Pedido.a_diccionario().
    """
    # TODO 2.2 - Crea el Cliente, la lista de LineaPedido y el Pedido.
    raise NotImplementedError('TODO 2.2: implementa construir_pedido()')


def cargar_pedidos(ruta):
    """Devuelve la lista de pedidos del JSON, o [] si no existe."""
    # TODO 2.3 - Comprueba la ruta con Path, abre con with y json.load,
    # y reconstruye cada pedido con construir_pedido().
    raise NotImplementedError('TODO 2.3: implementa cargar_pedidos()')


def guardar_pedidos(pedidos, ruta):
    """Escribe la lista de pedidos en JSON legible."""
    # TODO 2.4 - Convierte cada pedido con a_diccionario() y usa
    # json.dump(..., indent=2, ensure_ascii=False).
    raise NotImplementedError('TODO 2.4: implementa guardar_pedidos()')


def exportar_clientes_csv(pedidos, ruta):
    """Exporta una fila por pedido con cabecera fija."""
    # TODO 2.5 - Abre con newline='' y usa csv.DictWriter con los
    # campos: id_pedido, cliente, email, ciudad, total.
    raise NotImplementedError('TODO 2.5: implementa exportar_clientes_csv()')


# ---------------------------------------------------------------------------
# HITO 3 - Consola
# ---------------------------------------------------------------------------


def email_valido(email):
    """True si hay una arroba y un punto después de ella."""
    # TODO 3.1 - Busca '@' con in y '.' en la parte posterior.
    raise NotImplementedError('TODO 3.1: implementa email_valido()')


def cantidad_valida(texto):
    """True si el texto es un entero mayor que cero."""
    # TODO 3.2 - Comprueba con isdigit() y convierte a int.
    raise NotImplementedError('TODO 3.2: implementa cantidad_valida()')


def precio_valido(texto):
    """True si el texto es un número mayor que cero."""
    # TODO 3.3 - Convierte con float() dentro de un try/except.
    raise NotImplementedError('TODO 3.3: implementa precio_valido()')


def alta_pedido(pedidos):
    """Pide los datos por consola y añade un Pedido a la lista."""
    # TODO 3.4 - Pide nombre, email (en bucle mientras no sea válido),
    # ciudad, id y líneas hasta que el producto quede vacío.
    raise NotImplementedError('TODO 3.4: implementa alta_pedido()')


def listar_pedidos(pedidos):
    """Muestra una línea por pedido, o un aviso si la lista está vacía."""
    # TODO 3.5 - Recorre la lista y usa el formato del contrato.
    raise NotImplementedError('TODO 3.5: implementa listar_pedidos()')


def total_facturado(pedidos):
    """Suma el total de todos los pedidos y lo muestra."""
    # TODO 3.6 - Acumula pedido.total() y muestra dos decimales.
    raise NotImplementedError('TODO 3.6: implementa total_facturado()')


# ---------------------------------------------------------------------------
# Menú principal (ya está escrito: aquí no hay TODO)
# ---------------------------------------------------------------------------


def main():
    ruta_json = 'datos/pedidos.json'
    ruta_csv = 'datos/clientes.csv'
    Path('datos').mkdir(exist_ok=True)
    pedidos = cargar_pedidos(ruta_json)

    while True:
        print()
        print('=== GESTOR DE PEDIDOS ===')
        print('1. Alta de pedido')
        print('2. Listar pedidos')
        print('3. Total facturado')
        print('4. Exportar CSV')
        print('5. Salir')
        opcion = input('Elige una opcion: ')

        if opcion == '1':
            alta_pedido(pedidos)
        elif opcion == '2':
            listar_pedidos(pedidos)
        elif opcion == '3':
            total_facturado(pedidos)
        elif opcion == '4':
            exportar_clientes_csv(pedidos, ruta_csv)
            print('CSV exportado.')
        elif opcion == '5':
            guardar_pedidos(pedidos, ruta_json)
            exportar_clientes_csv(pedidos, ruta_csv)
            print('Datos guardados. Hasta pronto.')
            break
        else:
            print('Opcion no valida.')


if __name__ == '__main__':
    # Esta línea hace que main() solo se ejecute al lanzar el archivo
    # directamente, no cuando otro archivo lo importa.
    main()
