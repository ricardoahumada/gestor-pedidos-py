def _es_nombre_valido(nombre):
    """Devuelve True si el nombre es válido, False en caso contrario."""
    return isinstance(nombre, str) and len(nombre) >= 3
