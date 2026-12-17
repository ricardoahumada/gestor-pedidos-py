# gestion-pedidos

Solución de referencia del ejercicio integrador del Módulo 5. Mini-gestor de
pedidos convertido en un paquete instalable con layout `src/`.

## Requisitos

- Python 3.12 o superior.
- Git (opcional, para el control de versiones).

## Instalación

Windows (cmd):

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Linux y macOS:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

También se puede instalar directamente en modo editable:

```bash
python -m pip install -e .
```

## Uso

Listado de pedidos (punto de entrada del paquete):

```bash
python -m gestion_pedidos
```

El comando muestra el listado de pedidos leídos de `datos/pedidos.json` con el
identificador, el cliente y el total de cada pedido.

Menú interactivo equivalente al `gestor_pedidos.py` del Módulo 4:

```bash
python -m gestion_pedidos.consola
```

También se puede lanzar desde la raíz del proyecto con:

```bash
python gestor_pedidos.py
```

El menú permite dar de alta pedidos, listarlos, calcular el total facturado,
exportar `datos/clientes.csv` y guardar los cambios en `datos/pedidos.json`.

## Estructura

- `src/gestion_pedidos/`: código del paquete (modelos, servicios, punto de
  entrada y consola interactiva).
- `gestor_pedidos.py`: lanzador del menú interactivo equivalente al del
  Módulo 4.
- `datos/pedidos.json`: datos de partida.
- `requirements.txt`: dependencias y enlace editable al proyecto.
- `pyproject.toml`: metadatos y configuración de construcción del paquete.
- `.gitignore`: ficheros y carpetas que no se versionan.
