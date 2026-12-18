from paq_saludos.auxiliares import _es_nombre_valido
import numpy as np

def saluda(nombre):
    """Devuelve un saludo personalizado."""
    # print("validando nombre...", es_nombre_valido(nombre))
    if not _es_nombre_valido(nombre):
        raise ValueError(f'Nombre inválido: {nombre}')
    return f'Hola, {nombre}!'



""" if __name__ == '__main__':
    print("Ejecutando saludos.py desde el prpio módulo")
    print(saluda('desde modulo'))
 """