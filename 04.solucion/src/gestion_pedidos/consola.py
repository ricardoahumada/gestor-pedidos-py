"""Interfaz de consola interactiva del gestor de pedidos."""

from pathlib import Path

from gestion_pedidos.modelos import LineaPedido
from gestion_pedidos.servicios import (
    alta_pedido,
    cantidad_valida,
    cargar_pedidos,
    email_valido,
    exportar_clientes_csv,
    guardar_pedidos,
    listado_pedidos,
    precio_valido,
    total_facturado,
)

RUTA_DATOS = Path(__file__).resolve().parents[2] / 'datos'
RUTA_PEDIDOS = RUTA_DATOS / 'pedidos.json'
RUTA_CLIENTES = RUTA_DATOS / 'clientes.csv'


def pedir_email():
    """Pide un email valido por consola y lo devuelve."""
    email = input('Email: ')
    while not email_valido(email):
        print('Email no valido. Debe contener una arroba y un punto despues.')
        email = input('Email: ')
    return email


def pedir_lineas():
    """Pide las lineas de un pedido hasta que el producto se deje vacio."""
    lineas = []
    while True:
        producto = input('Producto (vacio para terminar): ')
        if producto == '':
            return lineas
        precio_texto = input('Precio: ')
        while not precio_valido(precio_texto):
            print('Precio no valido. Debe ser un numero mayor que cero.')
            precio_texto = input('Precio: ')
        cantidad_texto = input('Cantidad: ')
        while not cantidad_valida(cantidad_texto):
            print('Cantidad no valida. Debe ser un entero mayor que cero.')
            cantidad_texto = input('Cantidad: ')
        precio_numero = float(precio_texto.replace(',', '.'))
        lineas.append(
            LineaPedido(producto, precio_numero, int(cantidad_texto))
        )


def alta_pedido_en_consola(pedidos):
    """Pide los datos de un pedido y lo anade a la lista."""
    nombre = input('Nombre del cliente: ')
    email = pedir_email()
    ciudad = input('Ciudad: ')
    id_pedido = input('ID del pedido: ')
    lineas = pedir_lineas()
    pedido = alta_pedido(id_pedido, nombre, email, ciudad, lineas)
    if pedido is None:
        print('No se pudo crear el pedido.')
        return
    pedidos.append(pedido)
    print('Pedido anadido.')


def listar_pedidos(pedidos):
    """Imprime el listado de pedidos o un aviso si no hay ninguno."""
    print('=== LISTADO DE PEDIDOS ===')
    if not pedidos:
        print('No hay pedidos.')
        return
    print(listado_pedidos(pedidos))


def mostrar_total_facturado(pedidos):
    """Imprime el importe total facturado por todos los pedidos."""
    print(f'Total facturado: {total_facturado(pedidos):.2f} EUR')


def main():
    """Ejecuta el menu interactivo del gestor de pedidos."""
    RUTA_DATOS.mkdir(parents=True, exist_ok=True)
    pedidos = cargar_pedidos(RUTA_PEDIDOS)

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
            alta_pedido_en_consola(pedidos)
        elif opcion == '2':
            listar_pedidos(pedidos)
        elif opcion == '3':
            mostrar_total_facturado(pedidos)
        elif opcion == '4':
            exportar_clientes_csv(pedidos, RUTA_CLIENTES)
            print('CSV exportado.')
        elif opcion == '5':
            guardar_pedidos(pedidos, RUTA_PEDIDOS)
            exportar_clientes_csv(pedidos, RUTA_CLIENTES)
            print('Datos guardados. Hasta pronto.')
            break
        else:
            print('Opcion no valida.')


if __name__ == '__main__':
    main()
