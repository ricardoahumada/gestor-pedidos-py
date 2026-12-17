"""Servicios del gestor de pedidos: validacion, persistencia y listado."""

import csv
import json
from pathlib import Path

from gestion_pedidos.modelos import Cliente, LineaPedido, Pedido


def email_valido(email):
    """Comprueba que el email contiene una arroba y un punto despues."""
    if '@' not in email:
        return False
    posicion_arroba = email.find('@')
    return '.' in email[posicion_arroba + 1:]


def cantidad_valida(texto):
    """Comprueba que el texto es un entero mayor que cero."""
    if not texto.isdigit():
        return False
    return int(texto) > 0


def precio_valido(texto):
    """Comprueba que el texto es un numero mayor que cero."""
    texto = texto.replace(',', '.')
    if texto.count('.') > 1:
        return False
    partes = texto.split('.')
    for parte in partes:
        if not parte.isdigit():
            return False
    return float(texto) > 0


def linea_desde_texto(producto, precio, cantidad):
    """Crea una LineaPedido desde textos validados, o None si no lo son."""
    if not precio_valido(precio) or not cantidad_valida(cantidad):
        return None
    precio_numero = float(precio.replace(',', '.'))
    return LineaPedido(producto, precio_numero, int(cantidad))


def alta_pedido(identificador, nombre, email, ciudad, lineas):
    """Crea un Pedido si el email es valido; devuelve None si no lo es."""
    if not email_valido(email):
        return None
    cliente = Cliente(nombre, email, ciudad)
    return Pedido(identificador, cliente, lineas)


def pedido_desde_diccionario(datos):
    """Construye un objeto Pedido a partir de un diccionario."""
    cliente = Cliente(
        datos['cliente']['nombre'],
        datos['cliente']['email'],
        datos['cliente']['ciudad'],
    )
    lineas = []
    for linea in datos['lineas']:
        lineas.append(
            LineaPedido(linea['producto'], linea['precio'], linea['cantidad'])
        )
    return Pedido(datos['id'], cliente, lineas)


def cargar_pedidos(ruta):
    """Lee el fichero JSON y devuelve la lista de pedidos."""
    ruta = Path(ruta)
    if not ruta.exists():
        return []
    with open(ruta, encoding='utf-8') as fichero:
        datos = json.load(fichero)
    pedidos = []
    for datos_pedido in datos:
        pedidos.append(pedido_desde_diccionario(datos_pedido))
    return pedidos


def guardar_pedidos(pedidos, ruta):
    """Guarda la lista de pedidos en el fichero JSON."""
    datos = []
    for pedido in pedidos:
        datos.append(pedido.a_diccionario())
    with open(ruta, 'w', encoding='utf-8') as fichero:
        json.dump(datos, fichero, indent=2, ensure_ascii=False)


def listado_pedidos(pedidos):
    """Devuelve un texto con el listado de pedidos."""
    lineas = []
    for pedido in pedidos:
        lineas.append(
            f'Pedido {pedido.identificador} - '
            f'Cliente: {pedido.cliente.nombre} - '
            f'Total: {pedido.total():.2f} EUR'
        )
    return '\n'.join(lineas)


def total_facturado(pedidos):
    """Devuelve la suma de los totales de todos los pedidos."""
    total = 0.0
    for pedido in pedidos:
        total = total + pedido.total()
    return total


def exportar_clientes_csv(pedidos, ruta):
    """Exporta una fila por pedido a un CSV con cabecera fija."""
    campos = ['id_pedido', 'cliente', 'email', 'ciudad', 'total']
    with open(ruta, 'w', newline='', encoding='utf-8') as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=campos)
        escritor.writeheader()
        for pedido in pedidos:
            escritor.writerow({
                'id_pedido': pedido.identificador,
                'cliente': pedido.cliente.nombre,
                'email': pedido.cliente.email,
                'ciudad': pedido.cliente.ciudad,
                'total': pedido.total(),
            })
