"""Modelos de datos del gestor de pedidos."""


class Cliente:
    """Representa un cliente del gestor de pedidos."""

    def __init__(self, nombre, email, ciudad):
        """Inicializa un cliente con nombre, email y ciudad."""
        self.nombre = nombre
        self.email = email
        self.ciudad = ciudad

    def saludo(self):
        """Devuelve un saludo personalizado para el cliente."""
        return f'Hola, soy {self.nombre}'

    def __str__(self):
        """Devuelve una representacion legible del cliente."""
        return f'{self.nombre} ({self.email}) - {self.ciudad}'


class LineaPedido:
    """Representa una linea de un pedido."""

    def __init__(self, producto, precio, cantidad):
        """Inicializa una linea con producto, precio y cantidad."""
        self.producto = producto
        self.precio = precio
        self.cantidad = cantidad

    def subtotal(self):
        """Devuelve el importe total de la linea."""
        return self.precio * self.cantidad


class Pedido:
    """Representa un pedido con un cliente y varias lineas."""

    def __init__(self, identificador, cliente, lineas):
        """Inicializa un pedido con identificador, cliente y lineas."""
        self.identificador = identificador
        self.cliente = cliente
        self.lineas = lineas

    def total(self):
        """Devuelve el importe total del pedido."""
        total = 0.0
        for linea in self.lineas:
            total = total + linea.subtotal()
        return total

    def numero_articulos(self):
        """Devuelve el numero total de articulos del pedido."""
        articulos = 0
        for linea in self.lineas:
            articulos = articulos + linea.cantidad
        return articulos

    def a_diccionario(self):
        """Devuelve el pedido como diccionario para serializar a JSON."""
        lineas = []
        for linea in self.lineas:
            lineas.append({
                'producto': linea.producto,
                'precio': linea.precio,
                'cantidad': linea.cantidad,
            })
        return {
            'id': self.identificador,
            'cliente': {
                'nombre': self.cliente.nombre,
                'email': self.cliente.email,
                'ciudad': self.cliente.ciudad,
            },
            'lineas': lineas,
        }
