"""Ejemplo corregido segun PEP 8 para la demo de buenas practicas."""


class Cliente:
    """Representa un cliente con nombre, email y ciudad."""

    def __init__(self, nombre, email, ciudad):
        """Inicializa los datos del cliente."""
        self.nombre = nombre
        self.email = email
        self.ciudad = ciudad

    def saludo(self):
        """Devuelve un saludo con los datos del cliente."""
        return (
            f'Hola, soy {self.nombre}, vivo en {self.ciudad} '
            f'y mi correo es {self.email}'
        )
