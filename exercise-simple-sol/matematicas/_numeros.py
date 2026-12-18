"""Utilidades internas para validar numeros."""


def _es_numero(valor):
    """Devuelve True si valor es int o float y False en caso contrario."""
    return isinstance(valor, (int, float))
