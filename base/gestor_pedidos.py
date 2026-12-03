"""Mini-gestor de pedidos por consola con persistencia en JSON y CSV."""

import csv
import json
from pathlib import Path


class Cliente:
    def __init__(self, nombre, email, ciudad):
        self.nombre = nombre
        self.email = email
        self.ciudad = ciudad

    def saludo(self):
        return f'Hola, soy {self.nombre} de {self.ciudad}'

    def __str__(self):
        return f'{self.nombre} <{self.email}>'


class LineaPedido:
    def __init__(self, producto, precio, cantidad):
        self.producto = producto
        self.precio = precio
        self.cantidad = cantidad

    def subtotal(self):
        return self.precio * self.cantidad


class Pedido:
    def __init__(self, id, cliente, lineas):
        self.id = id
        self.cliente = cliente
        self.lineas = lineas

    def total(self):
        total = 0.0
        for linea in self.lineas:
            total = total + linea.subtotal()
        return total

    def numero_articulos(self):
        total = 0
        for linea in self.lineas:
            total = total + linea.cantidad
        return total

    def a_diccionario(self):
        lineas = []
        for linea in self.lineas:
            lineas.append({
                'producto': linea.producto,
                'precio': linea.precio,
                'cantidad': linea.cantidad,
            })
        return {
            'id': self.id,
            'cliente': {
                'nombre': self.cliente.nombre,
                'email': self.cliente.email,
                'ciudad': self.cliente.ciudad,
            },
            'lineas': lineas,
        }


def email_valido(email):
    """Comprueba que el email tiene arroba y un punto despues."""
    if '@' not in email:
        return False
    posicion_arroba = email.index('@')
    return '.' in email[posicion_arroba + 1:]


def cantidad_valida(texto):
    """Comprueba que el texto es un entero mayor que cero."""
    if not texto.isdigit():
        return False
    return int(texto) > 0


def precio_valido(texto):
    """Comprueba que el texto es un numero mayor que cero."""
    try:
        valor = float(texto)
    except ValueError:
        return False
    return valor > 0


def construir_pedido(datos):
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
    if not Path(ruta).exists():
        return []
    with open(ruta, 'r', encoding='utf-8') as f:
        datos = json.load(f)
    pedidos = []
    for item in datos:
        pedidos.append(construir_pedido(item))
    return pedidos


def guardar_pedidos(pedidos, ruta):
    datos = []
    for pedido in pedidos:
        datos.append(pedido.a_diccionario())
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)


def exportar_clientes_csv(pedidos, ruta):
    campos = ['id_pedido', 'cliente', 'email', 'ciudad', 'total']
    with open(ruta, 'w', newline='', encoding='utf-8') as f:
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        for pedido in pedidos:
            escritor.writerow({
                'id_pedido': pedido.id,
                'cliente': pedido.cliente.nombre,
                'email': pedido.cliente.email,
                'ciudad': pedido.cliente.ciudad,
                'total': pedido.total(),
            })


def alta_pedido(pedidos):
    nombre = input('Nombre del cliente: ')
    email = input('Email: ')
    while not email_valido(email):
        print('Email no valido. Debe contener una arroba y un punto despues.')
        email = input('Email: ')
    ciudad = input('Ciudad: ')
    cliente = Cliente(nombre, email, ciudad)

    id_pedido = input('ID del pedido: ')
    lineas = []
    while True:
        producto = input('Producto (vacio para terminar): ')
        if producto == '':
            break
        precio_texto = input('Precio: ')
        while not precio_valido(precio_texto):
            print('Precio no valido. Debe ser un numero mayor que cero.')
            precio_texto = input('Precio: ')
        cantidad_texto = input('Cantidad: ')
        while not cantidad_valida(cantidad_texto):
            print('Cantidad no valida. Debe ser un entero mayor que cero.')
            cantidad_texto = input('Cantidad: ')
        lineas.append(
            LineaPedido(producto, float(precio_texto), int(cantidad_texto))
        )

    pedidos.append(Pedido(id_pedido, cliente, lineas))
    print('Pedido anadido.')


def listar_pedidos(pedidos):
    if not pedidos:
        print('No hay pedidos.')
        return
    for pedido in pedidos:
        print(
            pedido.id, '-', pedido.cliente.nombre, '-',
            f'{pedido.total():.2f} EUR'
        )


def total_facturado(pedidos):
    total = 0.0
    for pedido in pedidos:
        total = total + pedido.total()
    print(f'Total facturado: {total:.2f} EUR')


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
    main()
