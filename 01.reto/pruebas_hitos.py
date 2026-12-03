"""Comprobaciones de los hitos 1 y 2 del reto integrador.

Uso, desde esta carpeta y con `gestor_pedidos.py` ya copiado:

    python pruebas_hitos.py

Al principio solo funcionará la prueba del hito 1. Cuando termines el
hito 2, comenta `probar_hito_1()` y descomenta `probar_hito_2()`.
"""

from gestor_pedidos import Cliente, LineaPedido, Pedido
from gestor_pedidos import cargar_pedidos, guardar_pedidos
from gestor_pedidos import exportar_clientes_csv


def pedido_de_prueba():
    """Devuelve el pedido P001 con tres líneas: total 174.89 EUR."""
    cliente = Cliente('Ana', 'ana@correo.es', 'Sevilla')
    lineas = [
        LineaPedido('Camiseta', 19.95, 2),
        LineaPedido('Teclado', 89.99, 1),
        LineaPedido('Raton', 45.00, 1),
    ]
    return Pedido('P001', cliente, lineas)


def probar_hito_1():
    """Comprueba clases, composición y totales sin ficheros."""
    pedido = pedido_de_prueba()
    print('Cliente:', pedido.cliente)
    print('Saludo:', pedido.cliente.saludo())
    print('Camiseta:', f'{pedido.lineas[0].subtotal():.2f} EUR')
    print(
        pedido.id, '-', pedido.cliente.nombre, '-',
        f'{pedido.total():.2f} EUR'
    )
    print('Articulos:', pedido.numero_articulos())


def probar_hito_2():
    """Guarda, vuelve a cargar y exporta para comprobar la ida y vuelta."""
    pedidos = [pedido_de_prueba()]
    guardar_pedidos(pedidos, 'datos/prueba_hito_2.json')
    exportar_clientes_csv(pedidos, 'datos/prueba_hito_2.csv')
    recuperados = cargar_pedidos('datos/prueba_hito_2.json')
    print('Pedidos recuperados:', len(recuperados))
    print(
        recuperados[0].id, '-', recuperados[0].cliente.nombre, '-',
        f'{recuperados[0].total():.2f} EUR'
    )
    print('Articulos:', recuperados[0].numero_articulos())


if __name__ == '__main__':
    probar_hito_1()
    # probar_hito_2()
