"""Operaciones matematicas basicas del paquete matematicas."""

from matematicas._numeros import _es_numero


def suma(a, b):
    """Devuelve la suma de dos numeros o None si alguno no es numerico."""
    if not (_es_numero(a) and _es_numero(b)):
        return None
    return a + b


def resta(a, b):
    """Devuelve la resta de dos numeros o None si alguno no es numerico."""
    if not (_es_numero(a) and _es_numero(b)):
        return None
    return a - b


def multiplicacion(a, b):
    """Devuelve el producto de dos numeros o None si alguno no es numerico."""
    if not (_es_numero(a) and _es_numero(b)):
        return None
    return a * b


def division(a, b):
    """Devuelve la division de dos numeros o None si no es valida."""
    if not (_es_numero(a) and _es_numero(b)):
        return None
    if b == 0:
        return None
    return a / b
