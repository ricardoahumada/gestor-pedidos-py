"""Punto de entrada del paquete gestion_pedidos."""

from pathlib import Path

from gestion_pedidos.servicios import cargar_pedidos, listado_pedidos

RUTA_PEDIDOS = Path(__file__).resolve().parents[2] / 'datos' / 'pedidos.json'


def main():
    """Imprime el listado de pedidos leido de datos/pedidos.json."""
    pedidos = cargar_pedidos(RUTA_PEDIDOS)
    print('=== LISTADO DE PEDIDOS ===')
    if not pedidos:
        print('No hay pedidos.')
        return
    print(listado_pedidos(pedidos))


if __name__ == '__main__':
    main()
